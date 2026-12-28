"""Independent, synthetic counterexample to interpreting rolling-window ACF as memory."""
import json, math, random, statistics
SEED=20261229
N=200000
H=5
r=random.Random(SEED)
e=[r.gauss(0,1) for _ in range(N+H-1)]
y=[sum(e[i:i+H])/math.sqrt(H) for i in range(N)]
a=[r.gauss(0,1)]
for i in range(1,N):
    a.append(.8*a[-1]+.6*r.gauss(0,1))
def corr(x,k):
    return statistics.correlation(x[:-k],x[k:])
def theoretical(h,k):
    if h<1 or k<0: raise ValueError('invalid window or lag')
    return max(h-k,0)/h
assert theoretical(5,1)==.8 and theoretical(5,5)==0
output={'seed':SEED,'n':N,'window':H,'theory':{'rolling_lag1':theoretical(H,1),'rolling_lag5':theoretical(H,5),'ar_lag1':.8,'ar_lag5':.8**5},'simulation':{'rolling_lag1':corr(y,1),'rolling_lag5':corr(y,5),'ar_lag1':corr(a,1),'ar_lag5':corr(a,5)}}
assert all(abs(output['theory'][k]-v)<.025 for k,v in output['simulation'].items()), output
print(json.dumps(output,indent=2,sort_keys=True))
