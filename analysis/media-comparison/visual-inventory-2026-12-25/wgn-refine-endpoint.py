"""Add the last available sample near 57s and a labelled overview with separate caption bars."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil,subprocess,zipfile
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
FF=ROOT/'work/bin/ffmpeg.exe'
SOURCE=OUT/'dKnwhokvgxE-video-only.mp4'
manifest=json.loads((OUT/'manifest.json').read_text())
def h(p):
    d=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):d.update(b)
    return {'sha256':d.hexdigest(),'byte_count':p.stat().st_size}
def run(name,args):
    cmd=[str(FF),'-hide_banner','-nostdin','-n',*args]
    p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120)
    (OUT/name).write_text(p.stderr+p.stdout,encoding='utf-8')
    if p.returncode:raise RuntimeError(name)
    manifest['commands'].append({'arguments':cmd,'returncode':p.returncode,'log':name})
    return p
endfile=OUT/'frames-030-057/endpoint.png'
p=run('endpoint.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',"select='between(t,56.98,57)',showinfo",'-frames:v','1',str(endfile)])
times=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.]+)',p.stderr)]
if not times or not 56.98<=times[0]<=57:raise ValueError('Endpoint not in expected window')
name=f'wgn-{times[0]:06.3f}s.png'
dest=endfile.with_name(name)
if dest.exists():raise ValueError('Existing endpoint')
endfile.rename(dest)
manifest['frames'].append({'sequence':len(manifest['frames'])+1,'youtube_seconds':times[0],'filename':name,**h(dest)})
manifest['actual_timestamps_seconds'].append(times[0])
manifest['frame_count']=len(manifest['frames'])
selection="select='between(t,30,57)*if(isnan(prev_selected_t),1,if(gte(t,56.98),1,gte(t-prev_selected_t,1)))'"
overview=OUT/'overview-labelled-030-057.png'
draw="drawtext=font='Arial':text='%{pts\\:hms}':fontsize=18:fontcolor=white:x=6:y=h-22"
p=run('overview-labelled.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',
    selection+',showinfo,scale=320:-1,pad=iw:ih+26:0:0:black,'+draw+',tile=4x7:padding=4:margin=4:color=black',
    '-frames:v','1','-update','1',str(overview)])
overview_times=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.]+)',p.stderr)]
if overview_times!=manifest['actual_timestamps_seconds']:raise ValueError('Overview samples mismatch')
manifest['version']=2
manifest['created_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
manifest['endpoint_note']='Added final in-window decoded frame at or after 56.98 seconds; ordinary samples are roughly one second apart.'
manifest['overview']={'filename':overview.name,**h(overview)}
manifest['commands'][-1]['selection_filter']=selection
manifest['source_integrity_after_extraction']=h(SOURCE)
if manifest['source_integrity_after_extraction']!=manifest['source_integrity']:raise ValueError('Source changed')
mp=OUT/'manifest-final.json'
mp.write_text(json.dumps(manifest,indent=2),encoding='utf-8')
cp=OUT/'timestamps-final.csv'
with cp.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(manifest['frames'][0]));w.writeheader();w.writerows(manifest['frames'])
zp=OUT/'wgn-stills-030-057-final.zip'
with zipfile.ZipFile(zp,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for file in [*sorted((OUT/'frames-030-057').glob('*.png')),mp,cp,overview]:z.write(file,file.relative_to(OUT))
cfg=json.loads((ROOT/'config/storage.local.json').read_text())
bp=Path(cfg['roots']['backup'])/'trials'/('youtube-stills-final-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
bp.mkdir(parents=True,exist_ok=False)
for file in [SOURCE,zp,mp,cp,overview,OUT/'intake.py',OUT/'extract_stills.py',Path(__file__)]:
    shutil.copy2(file,bp/file.name)
    if h(file)!=h(bp/file.name):raise ValueError('Backup mismatch')
print(json.dumps({'status':'ok','frames':manifest['frame_count'],'first_seconds':manifest['actual_timestamps_seconds'][0],
    'last_seconds':manifest['actual_timestamps_seconds'][-1],'overview':str(overview),'zip':str(zp),'backup_verified':True}))
