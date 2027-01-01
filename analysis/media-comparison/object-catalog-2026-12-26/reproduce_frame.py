"""Re-extract one catalog PNG from its protected video into a new file."""
from pathlib import Path
import sys,argparse,subprocess,json
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'tools'))
import dossier as d
p=argparse.ArgumentParser();p.add_argument('--frame',required=True);p.add_argument('--output',required=True);args=p.parse_args()
index=d.load_json(Path(__file__).parent/'new-frame-index.json')['frames']
f=next((f for f in index if f['frame_id']==args.frame),None);assert f,'Unknown frame ID'
ds=d.Dataset(ROOT);a=ds._verify_asset(f['input_asset_id'],True)
out=Path(args.output).resolve();assert not out.exists(),'Never overwrite retained evidence'
out.parent.mkdir(parents=True,exist_ok=True)
command=[str(ROOT/'work/bin/ffmpeg.exe'),'-hide_banner','-nostdin','-n','-i',str(ds.resolve(a['storage'])),'-map','0:v:0','-an','-vf',f"select='gte(t,{f['source_pts_seconds']-0.000001:.9f})',showinfo",'-frames:v','1','-fps_mode','passthrough',str(out)]
r=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120)
out.with_suffix('.log').write_text(r.stderr,encoding='utf-8');assert r.returncode==0 and out.exists()
expected={k:f[k] for k in ['sha256','byte_count']};actual=d.hash_file(out)
result={'frame_id':args.frame,'source_asset':f['input_asset_id'],'source_pts_seconds':f['source_pts_seconds'],'expected':expected,'actual':actual,'byte_identical':expected==actual,'command':command,'checked_at':d.utcnow()}
out.with_suffix('.check.json').write_bytes(d.json_bytes(result));print(json.dumps(result));assert result['byte_identical']
