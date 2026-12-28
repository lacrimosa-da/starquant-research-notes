# PIT_MNAR_SYNTH_01 | no real financial data or trading operations
import random, statistics as s, json
from collections import defaultdict
N=2000; M=400; SEED=20261228
R=random.Random(SEED)
A=defaultdict(list); B=defaultdict(list); counts=defaultdict(int)
# All assets enter at t=0. Gross outcomes +/-1 percentage point, p=0.5.
# Tradeability known before returns and independent of return. Net cost .15pp.
# Survival is an outcome-dependent AFTER-return criterion. MCAR control uses same marginal retention.
for _ in range(N):
 y=[1.0 if R.random()<.5 else -1.0 for _ in range(M)]
 q=[R.random()<.65 for _ in y]
 u=[R.random() for _ in y]
 surv=[a < ((.98 if z>0 else .90) if l else (.92 if z>0 else .55)) for z,l,a in zip(y,q,u)]
 random_keep=[a < (.94 if l else .735) for l,a in zip(q,u)]
 all_net=[z-.15 for z in y]
 masks={'all_pit':[True]*M,'future_survivor':surv,'tradeable_pit':q,'tradeable_future_survivor':[l and v for l,v in zip(q,surv)],'random_survival_control':random_keep}
 for key,mask in masks.items():
  sample=[z for z,m in zip(all_net,mask) if m];assert sample
  A[key].append(s.mean(sample));counts[key]+=len(sample)
 # Pairwise contrast, same realized returns.
 A['survivor_minus_pit'].append(A['future_survivor'][-1]-A['all_pit'][-1])
 A['random_minus_pit'].append(A['random_survival_control'][-1]-A['all_pit'][-1])
# B: true p(win)=.47, gross +/-1pp; net fee .10pp => population -0.16pp.
# Retention p(win)=.95, p(loss)=.45 or .15, random retention matched to average rate.
# Known support [-1.1, .9] pp. Bounds for actual finite-sample full mean, no inference claim.
for _ in range(N):
 y=[.9 if R.random()<.47 else -1.1 for _ in range(M)]
 u=[R.random() for _ in y]; truth=s.mean(y);assert abs(truth)<=1.1
 for key,pw,pl in [('MCAR',.47*.95+.53*.45,.47*.95+.53*.45),('MNAR_moderate',.95,.45),('MNAR_severe',.95,.15),('MNAR_reverse',.45,.95)]:
  obs=[z for z,a in zip(y,u) if a<(pw if z>0 else pl)];miss=M-len(obs);assert obs and miss
  observed=s.mean(obs);lo=(sum(obs)-1.1*miss)/M;hi=(sum(obs)+.9*miss)/M;tip=-sum(obs)/miss
  assert lo-1e-12<=truth<=hi+1e-12
  assert abs((len(obs)*observed+miss*tip)/M)<1e-12
  for name,v in [('truth',truth),('observed',observed),('bias',observed-truth),('missing_rate',miss/M),('lower',lo),('upper',hi),('tipping_missing_mean',tip)]:B[key+'_'+name].append(v)
  counts[key+'_wrong_positive']+=int(truth<0 and observed>0);counts[key+'_truth_negative']+=int(truth<0);counts[key+'_ambiguity']+=int(lo<=0<=hi)
  counts[key+'_bound_covered']+=int(lo-1e-12<=truth<=hi+1e-12)
def summary(x):
 v=sorted(x);return {'mean':round(s.mean(v),6),'q025':round(v[int(.025*N)],6),'q975':round(v[int(.975*N)-1],6),'positive_rate':round(sum(i>0 for i in v)/N,6)}
# Independent algebra expectations for A and B (ratio of population sums, finite samples approximate).
pw=.65*.98+.35*.92;pl=.65*.90+.35*.55
expectedA={'all_pit':-.15,'future_survivor':(pw-pl)/(pw+pl)-.15,'tradeable_pit':-.15,'tradeable_future_survivor':(.98-.90)/(.98+.90)-.15,'random_survival_control':-.15}
for k,v in expectedA.items():assert abs(s.mean(A[k])-v)<.012,(k,v,s.mean(A[k]))
expectedB={}
for key,pw,pl in [('MCAR',.47*.95+.53*.45,.47*.95+.53*.45),('MNAR_moderate',.95,.45),('MNAR_severe',.95,.15),('MNAR_reverse',.45,.95)]:
 expectedB[key]=(.47*pw*.9-.53*pl*1.1)/(.47*pw+.53*pl)
 assert abs(s.mean(B[key+'_observed'])-expectedB[key])<.012
 assert counts[key+'_bound_covered']==N
out={'seed':SEED,'replications':N,'cross_section_assets':M,'unit':'percentage points per synthetic one-period equally-weighted cross-section; not annualized or market returns','A':{k:summary(v) for k,v in A.items()},'A_mean_counts':{k:counts[k]/N for k in expectedA},'A_analytic':expectedA,'B':{k:summary(v) for k,v in B.items()},'B_analytic':expectedB,'B_wrong_positive_given_true_negative':{k:counts[k+'_wrong_positive']/counts[k+'_truth_negative'] for k in expectedB},'B_bound_coverage':{k:counts[k+'_bound_covered']/N for k in expectedB},'B_bound_ambiguity':{k:counts[k+'_ambiguity']/N for k in expectedB}}
print(json.dumps(out,indent=2,sort_keys=True))
