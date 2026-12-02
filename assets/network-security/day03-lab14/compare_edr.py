"""Own fictional timeline/action claims; no EDR API or network actions."""
import json,sys
from pathlib import Path
from datetime import datetime

def instant(s):
 if not isinstance(s,str):raise ValueError('timestamp must be text')
 t=datetime.fromisoformat(s)
 if t.tzinfo is None or t.utcoffset() is None:raise ValueError('timezone required')
 return t

def unique(rows,fields):
 if not isinstance(rows,list):raise ValueError('list required')
 byid={};duplicates=0
 for row in rows:
  if not isinstance(row,dict) or set(row)!=fields:raise ValueError('invalid fields')
  key=row['id']
  if not isinstance(key,str) or not key:raise ValueError('nonempty id required')
  if key in byid:
   if byid[key]!=row:raise ValueError('conflicting duplicate id')
   duplicates+=1
  else:byid[key]=row
 return list(byid.values()),duplicates

def compare(data):
 if not isinstance(data,dict) or set(data)!={'events','actions'}:raise ValueError('invalid input fields')
 events,duplicates=unique(data['events'],{'id','host','kind','pid','proc_key','event_time','ingest_time','detail'});processes={}
 for row in events:
  if any(not isinstance(row[k],str) or not row[k] for k in ('host','detail')):raise ValueError('host/detail required')
  if row['kind'] not in ('process','connection','file'):raise ValueError('unsupported event kind')
  if type(row['pid']) is not int or row['pid']<=0:raise ValueError('positive PID required')
  key=row['proc_key']
  if key is not None and (not isinstance(key,str) or not key):raise ValueError('key text or null required')
  if instant(row['ingest_time'])<instant(row['event_time']):raise ValueError('fixture assumes nonnegative delay')
  if row['kind']=='process':
   if key is None or (row['host'],key) in processes:raise ValueError('unique keyed process required')
   processes[(row['host'],key)]=row
 events.sort(key=lambda x:(instant(x['event_time']),x['id']));links=[];unresolved=[];delays={}
 for row in events:
  delays[row['id']]=(instant(row['ingest_time'])-instant(row['event_time'])).total_seconds()
  if row['kind']=='process':continue
  proc=processes.get((row['host'],row['proc_key']))
  if proc is not None and proc['pid']==row['pid'] and instant(proc['event_time'])<=instant(row['event_time']):links.append(dict(process=proc['id'],activity=row['id']))
  else:unresolved.append(row['id'])
 actions,action_duplicates=unique(data['actions'],{'id','host','request','state','time'});requests={}
 for row in actions:
  if any(not isinstance(row[k],str) or not row[k] for k in ('host','request')):raise ValueError('host/request required')
  if row['state'] not in ('requested','pending','success','failed'):raise ValueError('unsupported state')
  instant(row['time']);key=row['host'],row['request']
  if row['state']=='requested':
   if key in requests:raise ValueError('ambiguous request')
   requests[key]=row
 states=[];orphan=[]
 for key,req in sorted(requests.items()):
  statuses=[x for x in actions if x['state']!='requested' and (x['host'],x['request'])==key and instant(x['time'])>=instant(req['time'])]
  latest=max(statuses,key=lambda x:(instant(x['time']),x['id'])) if statuses else req
  states.append(dict(request=req['request'],host=req['host'],latest_claim=latest['state'],effect_verified=False))
 for x in actions:
  req=requests.get((x['host'],x['request']))
  if x['state']!='requested' and (req is None or instant(x['time'])<instant(req['time'])):orphan.append(x['id'])
 return dict(unique_events=len(events),duplicate_event_rows=duplicates,event_order=[x['id'] for x in events],delay_seconds=delays,links=links,unresolved_activity=unresolved,action_claims=states,orphan_status=sorted(orphan),duplicate_action_rows=action_duplicates,actual_edr=False,actual_response=False,external_actions=0)

if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('usage: python compare_edr.py cases.json')
  print(json.dumps(compare(json.loads(Path(sys.argv[1]).read_text('utf-8'))),ensure_ascii=False,indent=2))
 except (ValueError,TypeError,OSError) as exc:print(str(exc),file=sys.stderr);sys.exit(2)
