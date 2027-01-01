"""Reproduce protected video-only survey/dense frames with original decoded PTS.
python .../extract_survey.py --output work/new-object-survey
"""
from pathlib import Path
import sys,json,re,subprocess,argparse,hashlib,shutil
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'tools'),str(ROOT/'work/pdf-tools')]
import dossier as d
import pymupdf
p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--dense',action='store_true');p.add_argument('--extra',action='store_true');p.add_argument('--resumed',action='store_true');args=p.parse_args()
out=ROOT/args.output;out.mkdir(parents=True,exist_ok=False)
ds=d.Dataset(ROOT);ff=ROOT/'work/bin/ffmpeg.exe'
ver=subprocess.run([str(ff),'-version'],capture_output=True,text=True,encoding='utf-8').stdout.splitlines()[0]
manifest={'created_at':d.utcnow(),'script':'analysis/media-comparison/object-catalog-2026-12-26/extract_survey.py','method':'Full source decode; select native frames by source frame index, preserve exact showinfo PTS; no audio, enhancement, interpolation, OCR or generative processing. Contact sheets are reduced labelled viewing aids; native PNGs retain dimensions.','tool':{'executable':'work/bin/ffmpeg.exe','version':ver,**d.hash_file(ff)},'sets':[]}
sets=[('wgn','AST-0033',30,57,15),('wttw','AST-0034',0,99.265834,30)]
if args.dense:sets=[('wttw-prop-a','AST-0034',28,36,8),('wttw-prop-b','AST-0034',70,80,8),('wttw-final','AST-0034',79,92,8),('wttw-start','AST-0034',2,5,4),('wttw-return','AST-0034',90,99.265834,8)]
if args.extra:sets=[('wttw-prop-early','AST-0034',22,25.5,4),('wgn-start','AST-0033',34,35,2),('wgn-end','AST-0033',50.3,51.3,2),('wgn-backdrop','AST-0033',36,36.8,2)]
if args.resumed:sets=[('wttw-crescent','AST-0034',6.2,6.8,1),('wttw-hand-early','AST-0034',68.5,70.1,4),('wttw-terminal','AST-0034',99.15,99.265834,1),('wgn-terminal','AST-0033',56.9,57,1)]
for label,asset,start,end,step in sets:
 a=ds._verify_asset(asset,True);folder=out/label;folder.mkdir()
 filt=f"select='gte(t,{start})*lt(t,{end})*not(mod(n,{step}))',showinfo"
 command=[str(ff),'-hide_banner','-nostdin','-n','-i',str(ds.resolve(a['storage'])),'-map','0:v:0','-an','-vf',filt,'-fps_mode','passthrough',str(folder/'frame-%04d.png')]
 r=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
 (folder/'ffmpeg.log').write_text(r.stderr,encoding='utf-8')
 assert r.returncode==0,r.stderr[-1000:]
 pts=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([\d.eE+-]+)',r.stderr)]
 files=sorted(folder.glob('frame-*.png'));assert len(pts)==len(files),(label,len(pts),len(files))
 frames=[{'frame_id':f'{label.upper()}-S{i+1:04}','input_asset_id':asset,'input_sha256':a['sha256'],'source_id':a['source_id'],'source_pts_seconds':t,'native_png':f.relative_to(ROOT).as_posix(),**d.hash_file(f)} for i,(t,f) in enumerate(zip(pts,files))]
 # Draw reduced images onto white labelled contact pages with PyMuPDF. No pixel edits to native evidence.
 contacts=[]
 for offset in range(0,len(frames),12):
  doc=pymupdf.open();page=doc.new_page(width=1440,height=876)
  for j,item in enumerate(frames[offset:offset+12]):
   col=j%4;row=j//4;x=col*360;y=row*292
   page.insert_text((x+5,y+13),f"{item['frame_id']} PTS {item['source_pts_seconds']:.6f}s",fontsize=9)
   page.insert_image(pymupdf.Rect(x,y+20,x+360,y+290),filename=str(ROOT/item['native_png']),keep_proportion=True)
  target=folder/f'contact-{offset//12+1:03}.png';page.get_pixmap(alpha=False).save(target)
  contacts.append({'path':target.relative_to(ROOT).as_posix(),'frame_ids':[f['frame_id'] for f in frames[offset:offset+12]],**d.hash_file(target)})
 item={'label':label,'asset':asset,'input_sha256':a['sha256'],'window':{'start_inclusive':start,'end_exclusive':end},'native_frame_step':step,'command':command,'frame_count':len(frames),'frames':frames,'contact_sheets':contacts,'max_observed_sample_gap_seconds':max([b-a for a,b in zip(pts,pts[1:])] or [0]),'limits':'Sampled frame inspection, not every encoded frame or continuous audio/motion viewing; source restoration and capture limits retained.'}
 manifest['sets'].append(item)
 (out/'manifest.json').write_bytes(d.json_bytes(manifest))
 print(json.dumps({'set':label,'frames':len(frames),'contacts':len(contacts)}),flush=True)
print(json.dumps({'output':str(out),'total_frames':sum(s['frame_count'] for s in manifest['sets'])}))
