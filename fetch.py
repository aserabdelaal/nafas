import json,urllib.request,collections,statistics,datetime
def get(u): return json.load(urllib.request.urlopen(u,timeout=120))
lat,lon=31.259,32.301
start="2022-01-01"; end=datetime.date.today().isoformat()
aq=get(f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&start_date={start}&end_date={end}&hourly=pm2_5,pm10,dust,nitrogen_dioxide,sulphur_dioxide,carbon_monoxide&timezone=Africa%2FCairo")
wx=get(f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&start_date={start}&end_date={end}&hourly=wind_speed_10m,wind_direction_10m,temperature_2m&timezone=Africa%2FCairo")
def daily(h):
    out=collections.defaultdict(lambda: collections.defaultdict(list))
    for i,ts in enumerate(h['time']):
        d=ts[:10]
        for k in h:
            if k=='time': continue
            v=h[k][i]
            if v is not None: out[d][k].append(v)
    return {d:{k:round(statistics.mean(v),2) for k,v in vals.items()} for d,vals in out.items()}
A=daily(aq['hourly']); W=daily(wx['hourly'])
def arc(service,where,fields):
    out=[]
    for off in (0,1000,2000,3000):
        u=(f"https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/{service}/FeatureServer/0/query?"
           f"where={where}&outFields={fields}&returnGeometry=false&f=json&resultOffset={off}&resultRecordCount=1000&orderByFields=date%20DESC")
        try: fs=get(u).get('features',[])
        except Exception: fs=[]
        out+=[f['attributes'] for f in fs]
        if len(fs)<1000: break
    return out
def idx(rows,key):
    d={}
    for r in rows:
        k=str(r.get('date'))[:10]
        if r.get(key) is not None: d[k]=r[key]
    return d
ports=idx(arc('Daily_Ports_Data',"portid%3D%27port192%27","date,portcalls"),'portcalls')
suez=idx(arc('Daily_Chokepoints_Data',"portid%3D%27chokepoint1%27","date,n_total"),'n_total')
rows=[]
for d in sorted(A):
    a=A[d]; w=W.get(d,{})
    rows.append({
      'd':d,
      'pm25':a.get('pm2_5'),'pm10':a.get('pm10'),'dust':a.get('dust'),
      'no2':a.get('nitrogen_dioxide'),'so2':a.get('sulphur_dioxide'),'co':a.get('carbon_monoxide'),
      'ws':w.get('wind_speed_10m'),'wd':w.get('wind_direction_10m'),'t':w.get('temperature_2m'),
      'ships':suez.get(d),'portcalls':ports.get(d)})
meta={'lat':lat,'lon':lon,'start':rows[0]['d'],'end':rows[-1]['d'],'days':len(rows),
      'source':'Open-Meteo CAMS/ERA5 + IMF PortWatch','generated':datetime.datetime.utcnow().isoformat()+'Z'}
json.dump({'meta':meta,'rows':rows},open('data.json','w'),ensure_ascii=False,separators=(',',':'))
print(meta)
print('rows with pm25:',sum(1 for r in rows if r['pm25'] is not None),
      'with wind:',sum(1 for r in rows if r['wd'] is not None),
      'with ships:',sum(1 for r in rows if r['ships'] is not None),
      'with portcalls:',sum(1 for r in rows if r['portcalls'] is not None))
import os; print('bytes',os.path.getsize('data.json'))
