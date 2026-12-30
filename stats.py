import json,statistics,collections
D=json.load(open('data.json')); R=[r for r in D['rows'] if r['pm25'] is not None]
print('days',len(R))
def q(v,p): v=sorted(v); return v[int(p*(len(v)-1))]
pm=[r['pm25'] for r in R]
print('PM2.5 mean %.1f median %.1f p90 %.1f max %.1f'%(statistics.mean(pm),q(pm,.5),q(pm,.9),max(pm)))
print('days >15: %.0f%%'%(100*sum(1 for x in pm if x>15)/len(pm)))
print('days >25: %.0f%%'%(100*sum(1 for x in pm if x>25)/len(pm)))
def corr(k1,k2):
    P=[(r[k1],r[k2]) for r in R if r[k1] is not None and r[k2] is not None]
    if len(P)<50: return None,len(P)
    mx=statistics.mean(a for a,_ in P); my=statistics.mean(b for _,b in P)
    num=sum((a-mx)*(b-my) for a,b in P); den=(sum((a-mx)**2 for a,_ in P)*sum((b-my)**2 for _,b in P))**.5
    return (num/den if den else None),len(P)
for k in ('dust','pm10','no2','so2','ships','portcalls','ws'):
    r,n=corr('pm25',k); print(f'corr(pm25,{k})={r if r is None else round(r,2)} n={n}')
mon=collections.defaultdict(list)
for r in R: mon[r['d'][:7]].append(r['pm25'])
mm={k:statistics.mean(v) for k,v in mon.items()}
by_month=collections.defaultdict(list)
for k,v in mm.items(): by_month[int(k[5:7])].append(v)
print('monthly climatology:', {m:round(statistics.mean(v),1) for m,v in sorted(by_month.items())})
def sector(w):
    w=w%360
    if w>=315 or w<45: return 'N/NE'
    if 45<=w<135: return 'E/SE'
    if 135<=w<225: return 'S/SW'
    return 'W/NW'
b=collections.defaultdict(list)
for r in R:
    if r['wd'] is not None: b[sector(r['wd'])].append(r['pm25'])
print('by sector:', {k:(len(v),round(statistics.mean(v),1)) for k,v in b.items()})
