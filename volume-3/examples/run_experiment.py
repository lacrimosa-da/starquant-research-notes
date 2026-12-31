import argparse, hashlib, json, math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
from scipy.stats import norm, t as student
ROOT=Path(__file__).resolve().parent
CONFIG={"seed":20261231,"stable_paths":10000,"T":180,"stable_start":40,"delta":0.22,"drift":0.40,"windows":[16,32],"noise_rho":[0.,0.6],"scenario":["NEVER","SHORT_ABRUPT","LONG_ABRUPT","LONG_GRADUAL"],"forecast_paths":3000,"forecast_train":80,"forecast_test":240,"ar":0.65,"beta":0.12,"noise_features":20,"group_paths":30}
def first(mask):
    return np.where(mask.any(axis=1),mask.argmax(axis=1),-1)
def med(x):
    return None if not len(x) else round(float(np.median(x)),3)
def stable():
    c=CONFIG; n,T=c['stable_paths'],c['T']; t=np.arange(T); out=[]
    for rho in c['noise_rho']:
        rng=np.random.default_rng(c['seed']+int(rho*100))
        e=rng.normal(size=(n,T)); e[:,1:]*=math.sqrt(1-rho*rho)
        err=lfilter([1],[1,-rho],e,axis=1)
        for case in c['scenario']:
            slope=np.full(T,c['drift']); start=c['stable_start']; end= None
            if case!='NEVER':
                end=start+(18 if case=='SHORT_ABRUPT' else 64)
                slope[start:end]=0
                if case=='LONG_GRADUAL':
                    slope[end:end+20]=np.linspace(0,c['drift'],20,endpoint=False)
            y=np.cumsum(slope)+err
            changed=np.flatnonzero((t>= (end or T)) & (np.abs(slope)>c['delta']))
            change=int(changed[0]) if len(changed) else None
            for w in c['windows']:
                x=np.arange(w)-(w-1)/2; weights=x/(x@x)
                # causal regression weights; no data after output timestamp
                est=lfilter(weights[::-1],[1],y,axis=1); est[:,:w-1]=np.nan
                true_window=np.zeros(T,dtype=bool)
                for k in range(w-1,T):
                    true_window[k]=np.all(np.abs(slope[k-w+2:k+1])<=c['delta'])
                truth=np.flatnonzero(true_window); earliest=int(truth[0]) if len(truth) else None
                actual_se=float(np.sqrt(weights @ (rho**np.abs(np.arange(w)[:,None]-np.arange(w)[None,:])) @weights))
                iid_se=float(np.sqrt(weights@weights))
                for method,z,se in [('POINT',0.,actual_se),('POINTWISE_95',norm.ppf(.975),actual_se),('BONFERRONI_KNOWN',norm.ppf(1-.05/(2*(T-w+1))),actual_se),('BONFERRONI_IID_MISSPEC',norm.ppf(1-.05/(2*(T-w+1))),iid_se)]:
                    cert=first(np.abs(est)+z*se < c['delta'])
                    good=(cert>=0)&true_window[np.maximum(cert,0)]
                    bad=(cert>=0)&~good
                    alert=first((np.abs(est)-z*se>c['delta']) & (t[None,:]>cert[:,None]) & good[:,None])
                    false_alarm=good&(alert>=0)&(alert<(change if change is not None else T))
                    detected=good&(alert>=0)&(alert>=(change if change is not None else T))
                    out.append(dict(case=case,rho=rho,window=w,method=method,known_se=round(actual_se,6),margin=round(float(z*se),6),first_true_timestamp=earliest,change_timestamp=change,cert_rate=round(float((cert>=0).mean()),6),false_cert_rate=round(float(bad.mean()),6),correct_cert_rate=round(float(good.mean()),6),miss_rate=round(float((cert<0).mean()),6),median_cert_delay=med(cert[good]-earliest) if earliest is not None else None,valid_cert_n=int(good.sum()),false_alarm_cond=round(float(false_alarm.sum()/good.sum()),6) if good.any() else None,detect_cond=round(float(detected.sum()/good.sum()),6) if good.any() else None,median_detect_delay=med(alert[detected]-change) if change is not None else None))
    return out
def mse_ci(d):
    m=float(d.mean()); se=float(d.std(ddof=1)/np.sqrt(len(d)))
    return [round(m,8),round(m-1.96*se,8),round(m+1.96*se,8)]
def forecast():
    c=CONFIG; rng=np.random.default_rng(c['seed']+1777); n=c['forecast_paths']; a=c['forecast_train']; b=c['forecast_test']; T=a+b
    feature=rng.normal(size=(n,T)); noise=rng.normal(size=(n,T,c['noise_features'])); eps=rng.normal(size=(n,T)); out=[]
    for label,beta,kind in [('NOISE_ONLY',0.,'noise'),('CLONE_OLD',0.,'clone'),('WEAK_SIGNAL_PLUS_NOISE',c['beta'],'many'),('WEAK_SIGNAL_ONLY',c['beta'],'one')]:
        y=np.concatenate([np.zeros((n,1)),lfilter([1],[1,-c['ar']],eps+beta*feature,axis=1)],axis=1)
        lag=y[:,:-1]; y=y[:,1:]
        X=np.stack([np.ones_like(lag),lag],axis=2)
        B=X[:,:a]; V=X[:,a:]
        coeff=np.linalg.solve(B.transpose(0,2,1)@B,(B.transpose(0,2,1)@y[:,:a,None]))
        pred=(V@coeff)[:,:,0]; residual=y[:,a:]-pred
        candidate=lag if kind=='clone' else feature
        if kind=='clone':
            # exact collinearity: fitted value space unchanged; no separate component
            inc=np.zeros_like(residual); score=np.zeros(n); valid=False
        else:
            ex=candidate[:,:,None] if kind=='one' else np.concatenate([candidate[:,:,None],noise],axis=2)
            XX=np.concatenate([X,ex],axis=2); A=XX[:,:a]; D=XX[:,a:]
            cc=np.linalg.solve(A.transpose(0,2,1)@A,A.transpose(0,2,1)@y[:,:a,None])
            inc=(D@cc)[:,:,0]-pred
            # prechosen candidate residualized on baseline lag using TRAIN only.
            # score on disjoint TEST, independent paths as clusters; NOT paper's Stein test.
            gc=np.linalg.solve(B.transpose(0,2,1)@B,B.transpose(0,2,1)@candidate[:,:a,None])
            new=candidate[:,a:]-(V@gc)[:,:,0]
            score=(residual*new).mean(axis=1); valid=True
        base=(residual**2).mean(axis=1); aug=((residual-inc)**2).mean(axis=1)
        grouped=score.reshape(-1,c['group_paths'])
        if valid:
            stat=grouped.mean(1)/(grouped.std(1,ddof=1)/math.sqrt(c['group_paths']))
            reject=float((np.abs(stat)>student.ppf(.975,c['group_paths']-1)).mean())
        else: reject=None
        out.append(dict(case=label,beta=beta,base_mse=round(float(base.mean()),8),aug_mse=round(float(aug.mean()),8),relative_mse_change=round(float(aug.mean()/base.mean()-1),8),paired_mse_diff_ci=mse_ci(aug-base),residual_score_ci=mse_ci(score),group_rejection_rate=reject,groups=len(grouped),clone_metric_identifiable=valid))
    return out
def selftest():
    w=16; x=np.arange(w)-(w-1)/2; ww=x/(x@x); y=np.arange(80,dtype=float)*.4
    obs=lfilter(ww[::-1],[1],y); assert np.allclose(obs[w-1:],.4)
    y2=y.copy();y2[40:]+=900
    assert np.array_equal(lfilter(ww[::-1],[1],y2)[:40],obs[:40])
    assert np.array_equal(first(np.array([[False,False],[False,True],[True,True]])),[-1,1,0])
    for rho in [0,.6]:
        c=rho**np.abs(np.arange(w)[:,None]-np.arange(w)[None,:])
        assert ww@c@ww>0
    assert abs(np.sum(ww))<1e-14
    return 5
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT/'result.json');p.add_argument('--test',action='store_true');a=p.parse_args()
    if a.test: print('PASS',selftest());raise SystemExit
    result={'config':CONFIG,'selftests':selftest(),'stable':stable(),'forecast':forecast(),'numpy':np.__version__}
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('result sha256',hashlib.sha256(a.out.read_bytes()).hexdigest(),'stable rows',len(result['stable']),'forecast rows',len(result['forecast']))
