"""Re-extract one registered inventory still from its protected input; never overwrite evidence."""
import argparse,json,re,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
import dossier as d

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--frame',required=True)
    p.add_argument('--output',required=True,help='New PNG path; must not exist')
    p.add_argument('--ffmpeg',default=str(ROOT/'work/bin/ffmpeg.exe'))
    a=p.parse_args()
    ds=d.Dataset(ROOT)
    index=d.load_json(ROOT/'analysis/media-comparison/visual-inventory-2026-12-25/frame-index.json')
    row=next((x for x in index if x['frame_id']==a.frame),None)
    d.require(row is not None,'frame_id','Unknown selected frame')
    frame=ds._verify_asset(row['asset_id'],True)
    source=ds._verify_asset(row['input_asset_id'],True)
    dest=Path(a.output).resolve();d.require(not dest.exists(),'output_exists','Choose a new output file',3)
    dest.parent.mkdir(parents=True,exist_ok=True)
    target=row['youtube_seconds']
    cmd=[a.ffmpeg,'-hide_banner','-nostdin','-n','-i',str(ds.resolve(source['storage'])),
         '-map','0:v:0','-an','-vf',f"select='gte(t,{target-0.000001:.9f})',showinfo",'-frames:v','1',str(dest)]
    result=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120)
    dest.with_suffix('.log').write_text(result.stderr,encoding='utf-8')
    d.require(result.returncode==0 and dest.exists(),'decode','Extraction failed; see log',5)
    actual=d.hash_file(dest)
    expected={k:frame[k] for k in ('sha256','byte_count')}
    print(json.dumps({'frame_id':a.frame,'timestamp_seconds':target,'expected':expected,'actual':actual,'byte_identical':actual==expected}))
    d.require(actual==expected,'reproduction_mismatch','Decoded still differs; preserve result and investigate tool/source/timebase',5)
if __name__=='__main__':main()
