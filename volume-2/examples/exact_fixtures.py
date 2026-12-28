from fractions import Fraction as F
import json
rows=[('A',20,False,True),('B',-10,True,False),('C',1,True,True),('D',2,True,True),('E',-1,True,True)]
def run(rows):
 choices={'hindsight_survivors':[r for r in rows if r[3]][:2],'listed_asof':rows[:2],'screen_then_rank':[r for r in rows if r[2]][:2],'rank_then_screen':[r for r in rows[:2] if r[2]]}
 return {k:{'picks':[r[0] for r in v], 'cash_slots':2-len(v), 'return_pp':str(F(sum(r[1] for r in v),2))} for k,v in choices.items()}
a=run(rows);assert [a[k]['return_pp'] for k in a]==['21/2','5','-9/2','-5']
ctrl=run([(n,r,True,True) for n,r,_,_ in rows]); assert all(c['picks']==['A','B'] and c['return_pp']=='5' for c in ctrl.values())
lo=F(8-20,10);hi=F(8+20,10);tip=F(-8,2);assert (lo,hi,tip)==(F(-6,5),F(14,5),F(-4));assert F(8+2*tip,10)==0
print(json.dumps({'ranking':a,'negative_control':ctrl,'MNAR_exact':{'observed_mean_pp':1,'lower_pp':str(lo),'upper_pp':str(hi),'tipping_pp':str(tip)}},indent=2))
