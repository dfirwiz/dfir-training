"""Own dependency/permission claims, not an OS access checker."""
import json,sys
from pathlib import Path

def AND(values):
 if any(v is False for v in values):return False
 return None if any(v is None for v in values) else True

def OR(values):
 if any(v is True for v in values):return True
 return None if any(v is None for v in values) else False

def flag(v):
 if v is not None and type(v) is not bool:raise ValueError('bool or null required')
 return v

def compare(data):
 if not isinstance(data,dict) or set(data)!={'paths','reads'}:raise ValueError('invalid fields')
 for key in ('paths','reads'):
  if not isinstance(data[key],list):raise ValueError('list required')
  seen=set()
  for row in data[key]:
   if not isinstance(row,dict) or not isinstance(row.get('id'),str) or not row['id'] or row['id'] in seen:raise ValueError('invalid or duplicate id')
   seen.add(row['id'])
 paths=[];reads=[]
 for row in data['paths']:
  if set(row)!={'id','required','separate_account','dependencies'}:raise ValueError('invalid path fields')
  required=row['required']
  if type(required) is not int or required not in (0,1,2):raise ValueError('invalid own level')
  nodes=row['dependencies']
  if not isinstance(nodes,list) or not nodes:raise ValueError('nonempty dependencies required')
  checks=[];seen=set()
  for node in nodes:
   if not isinstance(node,dict) or set(node)!={'id','level'} or not isinstance(node['id'],str) or not node['id'] or node['id'] in seen:raise ValueError('invalid dependency')
   seen.add(node['id']);v=node['level']
   if v is not None and (type(v) is not int or v not in (0,1,2)):raise ValueError('invalid own level')
   checks.append(None if v is None else v>=required)
  paths.append(dict(id=row['id'],dependency_checks=checks,path_claim=AND(checks+[flag(row['separate_account'])])))
 for row in data['reads']:
  if set(row)!={'id','acl_read','backup_held','backup_enabled','backup_mode'}:raise ValueError('invalid read fields')
  for key in ('acl_read','backup_held','backup_enabled','backup_mode'):flag(row[key])
  backup=AND([row[key] for key in ('backup_held','backup_enabled','backup_mode')]);reads.append(dict(id=row['id'],backup_route_claim=backup,some_read_route_claim=OR([row['acl_read'],backup])))
 return dict(paths=paths,reads=reads,actual_token_acl_query=False,actual_backup=False,external_actions=0)

if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('usage: python compare_authority.py cases.json')
  print(json.dumps(compare(json.loads(Path(sys.argv[1]).read_text('utf-8'))),ensure_ascii=False,indent=2))
 except (ValueError,TypeError,OSError) as exc:print(str(exc),file=sys.stderr);sys.exit(2)
