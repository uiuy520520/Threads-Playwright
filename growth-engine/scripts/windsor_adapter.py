"""Read-only adapter for exported Windsor get_data JSON; no credentials or network writes."""
import json, sys
from datetime import datetime, timezone
from collections import defaultdict
from engine import num, metrics
FIELDS = ('account_name','post_id','post_timestamp','post_media_type','post_views','post_likes','post_replies','post_reposts','post_quotes','post_shares','data_fetched_at')
def timestamp(s):
    d=datetime.fromisoformat(s.replace('Z','+00:00'))
    return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d.astimezone(timezone.utc)
def run(payload):
    if payload.get('error') or payload.get('status')!='done' or not isinstance(payload.get('data'),list):
        return {'status':'blocked','mode':'dry_run','reason':'source unavailable or incomplete'}
    latest={}; seen={}; rejected=0
    for row in payload['data']:
        try:
            account=row['account_name']; pid=row['post_id']; fetched=timestamp(row['data_fetched_at']); published=timestamp(row['post_timestamp'])
            if not isinstance(account,str) or not account or not isinstance(pid,str) or not pid or fetched<published: raise ValueError()
            key=(account,pid,fetched)
            if key in seen and seen[key]!=row: return {'status':'blocked','reason':'conflicting snapshot','mode':'dry_run'}
            seen[key]=row
            m={k:row.get('post_'+k) for k in ('views','likes','replies','reposts','quotes','shares')}
            if any(v is not None and not num(v) for v in m.values()): raise ValueError()
            record={'account':account,'type':row.get('post_media_type'),'age_hours':(fetched-published).total_seconds()/3600,**m,**metrics(m)}
            if (account,pid) not in latest or fetched>latest[(account,pid)][0]: latest[(account,pid)]=(fetched,record)
        except (KeyError,ValueError,TypeError,AttributeError): rejected+=1
    groups=defaultdict(list)
    for _,r in latest.values(): groups[(r['account'],r['type'],int(r['age_hours']//24))].append(r)
    output=[]
    for (account,kind,age),rows in groups.items():
        complete=[r for r in rows if all(num(r[k]) for k in ('views','likes','replies','reposts','quotes'))]
        v=sum(r['views'] for r in complete); e=sum(sum(r[k] for k in ('likes','replies','reposts','quotes')) for r in complete)
        output.append({'account':account,'type':kind,'age_day':age,'posts':len(rows),'complete':len(complete),'views':v if complete else None,'engagement_rate_pct':100*e/v if v else None})
    return {'status':'partial' if rejected or not latest or any(g['complete']!=g['posts'] for g in output) else 'success','mode':'dry_run','posts':len(latest),'rejected':rejected,'groups':output,'public_actions':0}
if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
