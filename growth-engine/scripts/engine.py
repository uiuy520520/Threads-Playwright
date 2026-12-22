import json,sys,math
from pathlib import Path
CONFIG=json.loads((Path(__file__).resolve().parents[1]/'config.json').read_text())
def num(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x) and x>=0
def score(row):
    if row.get('ad_status') not in ('organic','commercial_organic','paid_ad','branded_content'): return {'status':'review','score':None}
    if CONFIG['skip_ads'] and row['ad_status']=='paid_ad': return {'status':'excluded','score':None}
    w=CONFIG['weights']; v=[row.get(k) for k in w]
    if not all(num(x) and x<=100 for x in v): return {'status':'incomplete','score':None}
    return {'status':'scored','score':round(sum(row[k]*a for k,a in w.items())/sum(w.values()),2)}
def metrics(row):
    v=row.get('views'); a=[row.get(k) for k in ('likes','replies','reposts','quotes')]
    return {'engagement_rate_pct':round(sum(a)/v*100,4) if num(v) and v>0 and all(num(x) for x in a) else None}
if __name__=='__main__':
    data=json.loads(Path(sys.argv[1]).read_text()); print(json.dumps({'mode':'dry_run','patrol':[score(r) for r in data.get('patrol',[])],'metrics':[metrics(r) for r in data.get('metrics',[])]},ensure_ascii=False,indent=2))
