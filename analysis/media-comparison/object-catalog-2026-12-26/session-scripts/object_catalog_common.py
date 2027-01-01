from pathlib import Path
import sys,json,copy,datetime
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import dossier as d
ds=d.Dataset(ROOT)
OUT=ROOT/'analysis/media-comparison/object-catalog-2026-12-26'
OUT.mkdir(parents=True,exist_ok=True)
def save(name,obj):(OUT/name).write_bytes(d.json_bytes(obj))
def row(entity,identifier,**kw):
 r={k:({} if k in d.OBJECT_CELLS else [] if k.endswith('_json') else 'unknown') for k in d.HEADERS[entity]}
 r.update(id=identifier,revision=1,retired=False,legacy_aliases_json=[],unknowns_json={});r.update(kw)
 for k,v in r.items():
  if isinstance(v,str) and v in d.UNKNOWN:r['unknowns_json'][k]='Not established or not applicable to this bounded object/scene catalog.'
 return r
def create(entity,r):return dict(op='create',entity_type=entity,id=r['id'],fields=r)
def update(entity,identifier,**fields):return dict(op='update',entity_type=entity,id=identifier,expected_revision=ds.records()[identifier][1]['revision'],fields=fields)
def apply(reason,ops):
 c=dict(schema_version=1,actor='/root',reason=reason,expected_dataset_manifest=ds.manifest(),operations=ops)
 (ROOT/'work/object-catalog-latest-change.json').write_bytes(d.json_bytes(c))
 result=ds.apply(c)
 print(json.dumps({k:result.get(k) for k in ['status','changed_ids','transaction_id']}))
 return result
