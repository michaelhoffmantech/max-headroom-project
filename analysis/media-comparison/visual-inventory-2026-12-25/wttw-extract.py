"""Restored WTTW viewing-reference trial: unchanged video-only download, no new enhancement."""
from pathlib import Path
import csv,datetime,hashlib,json,math,re,shutil,subprocess,zipfile
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
SOURCE=OUT/'V01Dv_TcxTI-video-only.mp4'
FF=ROOT/'work/bin/ffmpeg.exe'
FRAMES=OUT/'frames-every-2s'
FRAMES.mkdir(exist_ok=False)
meta=json.loads((OUT/'source-metadata.json').read_text(encoding='utf-8'))
if meta['acodec']!='none':raise ValueError('Video-only stream required')
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return {'sha256':h.hexdigest(),'byte_count':path.stat().st_size}
cfg=json.loads((ROOT/'config/storage.local.json').read_text(encoding='utf-8'))
if cfg.get('owner_authorized') is not True:raise ValueError('No authorized backup')
backup=Path(cfg['roots']['backup'])/'trials'/('wttw-restored-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
backup.mkdir(parents=True,exist_ok=False)
source_hash=digest(SOURCE)
shutil.copy2(SOURCE,backup/SOURCE.name)
if digest(backup/SOURCE.name)!=source_hash:raise ValueError('Source backup mismatch; stop before decoding')
commands=[]
def run(log,args):
    cmd=[str(FF),'-hide_banner','-nostdin','-n',*args]
    p=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
    (OUT/log).write_text(p.stdout+p.stderr,encoding='utf-8')
    commands.append({'arguments':cmd,'returncode':p.returncode,'log':log})
    if p.returncode:raise RuntimeError(log)
    return p
select="select='if(isnan(prev_selected_t),1,gte(t-prev_selected_t,2))'"
p=run('frames.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',select+',showinfo',
    '-fps_mode','vfr',str(FRAMES/'frame-%04d.png')])
times=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.]+)',p.stderr)]
files=sorted(FRAMES.glob('*.png'))
if not files or len(files)!=len(times):raise ValueError('Timestamp/frame count mismatch')
rows=[{'sequence':i,'youtube_seconds':t,'filename':path.name,**digest(path)} for i,(path,t) in enumerate(zip(files,times),1)]
cp=OUT/'timestamps.csv'
with cp.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
draw="drawtext=font='Arial':text='%{pts\\:hms}  RESTORED':fontsize=15:fontcolor=white:x=5:y=h-22"
p=run('overviews.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',select+
    ',showinfo,scale=320:-1,pad=iw:ih+26:0:0:black,'+draw+',tile=5x5:padding=4:margin=4:color=black',
    '-fps_mode','vfr',str(OUT/'overview-restored-%02d.png')])
overview_times=[float(x) for x in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.]+)',p.stderr)]
if overview_times!=times:raise ValueError('Overview timestamps mismatch')
overviews=sorted(OUT.glob('overview-restored-*.png'))
if len(overviews)!=math.ceil(len(times)/25):raise ValueError('Unexpected overview count')
if digest(SOURCE)!=source_hash:raise ValueError('Source changed')
manifest={'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status':'Provisional viewing-reference extraction; restored/upscaled copy, not newly authenticated evidence',
    'source_url':'https://www.youtube.com/watch?v=V01Dv_TcxTI','video_id':meta['id'],'title':meta['title'],
    'uploader':meta.get('uploader'),'declared_processing':'Title labels restored, upscaled and CC; restoration methods and original inputs unverified',
    'format_id':meta['format_id'],'width':meta['width'],'height':meta['height'],'offered_fps':meta['fps'],
    'vcodec':meta['vcodec'],'acodec':meta['acodec'],'source_file':SOURCE.name,'source_integrity':source_hash,
    'input_backup_verified_before_decode':True,'backup_failure_domain':cfg['backup_failure_domain'],
    'selection_filter':select,'sampling_seconds':2,'frame_count':len(rows),'frames':rows,
    'overviews':[{'filename':p.name,**digest(p)} for p in overviews],
    'ffmpeg_version':subprocess.run([str(FF),'-version'],capture_output=True,text=True).stdout.splitlines()[0],
    'ffmpeg_integrity':digest(FF),'commands':commands,
    'limits':['File-relative timestamps only; no historical duration inferred',
        'Native dimensions of offered restored stream are not original 1987 resolving detail',
        'Original restoration/upscaling/caption procedure and capture lineage unknown',
        'No new enhancement, interpolation, sharpening, deinterlacing or generative processing applied',
        'Sparse two-second samples omit intermediate movement and brief details',
        'No audio fetched or inspected; no transcription or identity assessment',
        'Any proposed physical detail needs comparison with less-processed copies before use as a finding']}
mp=OUT/'manifest.json';mp.write_text(json.dumps(manifest,indent=2),encoding='utf-8')
zp=OUT/'wttw-restored-stills-every-2s.zip'
with zipfile.ZipFile(zp,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for path in [*files,cp,mp,*overviews]:z.write(path,path.relative_to(OUT))
for path in [zp,mp,cp,*overviews,OUT/'intake.py',Path(__file__)]:
    shutil.copy2(path,backup/path.name)
    if digest(path)!=digest(backup/path.name):raise ValueError('Output backup mismatch')
print(json.dumps({'status':'ok','frames':len(rows),'first_seconds':times[0],'last_seconds':times[-1],
    'overviews':[str(p) for p in overviews],'zip':str(zp),'backup_verified':True}))
