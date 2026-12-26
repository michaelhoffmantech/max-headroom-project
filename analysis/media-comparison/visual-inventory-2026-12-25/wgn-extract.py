"""Exact-source PNG extraction trial; video-only input, no enhancement or research claims."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import re
import shutil
import subprocess
import zipfile

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
SOURCE = OUT/'dKnwhokvgxE-video-only.mp4'
FFMPEG = ROOT/'work/bin/ffmpeg.exe'
FRAMES = OUT/'frames-030-057'
FRAMES.mkdir(exist_ok=False)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda:handle.read(1024*1024),b''):
            h.update(block)
    return {'sha256':h.hexdigest(),'byte_count':path.stat().st_size}

stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
storage=json.loads((ROOT/'config/storage.local.json').read_text(encoding='utf-8'))
if storage.get('owner_authorized') is not True:
    raise ValueError('No existing authorized backup configuration')
backup=Path(storage['roots']['backup'])/'trials'/f'youtube-stills-{stamp}'
backup.mkdir(parents=True,exist_ok=False)
original=digest(SOURCE)
shutil.copy2(SOURCE,backup/SOURCE.name)
if digest(backup/SOURCE.name)!=original:
    raise ValueError('Input backup verification failed; do not decode')

selection="select='between(t,30,57)*if(isnan(prev_selected_t),1,gte(t-prev_selected_t,1))'"
commands=[]
def run(name,args):
    cmd=[str(FFMPEG),'-hide_banner','-nostdin','-n',*args]
    result=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120)
    (OUT/name).write_text(result.stdout+result.stderr,encoding='utf-8')
    commands.append({'arguments':cmd,'returncode':result.returncode,'log':name})
    if result.returncode:
        raise RuntimeError(f'FFmpeg failed; inspect {name}')
    return result

frames=run('frames.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',selection+',showinfo',
    '-fps_mode','vfr',str(FRAMES/'frame-%04d.png')])
times=[float(value) for value in re.findall(r'\bn:\s*\d+\s+pts:\s*-?\d+\s+pts_time:([-\d.]+)',frames.stderr)]
files=sorted(FRAMES.glob('*.png'))
if not times or len(times)!=len(files) or any(not 30<=t<=57 for t in times):
    raise ValueError('Extracted timestamps/frame count inconsistent')
rows=[]
for i,(path,t) in enumerate(zip(files,times),1):
    new=path.with_name(f'wgn-{t:06.3f}s.png')
    if new.exists():raise ValueError('Timestamp filename collision')
    path.rename(new)
    rows.append({'sequence':i,'youtube_seconds':t,'filename':new.name,**digest(new)})
with (OUT/'timestamps.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=list(rows[0]))
    writer.writeheader();writer.writerows(rows)

columns=4
gridrows=(len(rows)+columns-1)//columns
contact=OUT/'overview-030-057.png'
draw="drawtext=font='Arial':text='%{pts\\:hms}':fontsize=17:fontcolor=white:box=1:boxcolor=black@0.85:x=5:y=h-th-5"
run('overview.log',['-i',str(SOURCE),'-map','0:v:0','-an','-vf',
    selection+f',scale=320:-1,{draw},tile={columns}x{gridrows}:padding=4:margin=4:color=black',
    '-frames:v','1','-update','1',str(contact)])
if digest(SOURCE)!=original:raise ValueError('Input changed')

metadata=json.loads((OUT/'source-metadata.json').read_text(encoding='utf-8'))
manifest={'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status':'Provisional tooling trial; not registered evidence or a historical finding',
    'source_url':'https://www.youtube.com/watch?v=dKnwhokvgxE','video_id':metadata['id'],
    'title':metadata['title'],'uploader':metadata.get('uploader'),
    'format_id':metadata['format_id'],'codec':metadata['vcodec'],'audio_codec':metadata['acodec'],
    'width':metadata['width'],'height':metadata['height'],'fps':metadata['fps'],
    'source_file':SOURCE.name,'source_integrity':original,'input_backup_verified_before_decode':True,
    'backup_failure_domain':storage['backup_failure_domain'],
    'requested_window_seconds':[30,57],'selection_filter':selection,
    'actual_timestamps_seconds':times,'frame_count':len(rows),'frames':rows,
    'ffmpeg':{'file':str(FFMPEG),'integrity':digest(FFMPEG),
       'version':subprocess.run([str(FFMPEG),'-version'],capture_output=True,text=True).stdout.splitlines()[0]},
    'commands':commands,'overview':{'filename':contact.name,**digest(contact)},
    'limits':['File-relative YouTube timestamps, not 1987 broadcast clock times',
        'PNG frames retain decoded offered-stream dimensions; source upload may already be processed',
        'Overview alone is downscaled and timestamp-labelled; individual PNGs have no resizing or labels',
        'Roughly one-second samples omit intermediate frames; not exhaustive visual inspection',
        'No audio fetched, no generative processing, no interpolation, sharpening or deinterlacing',
        'No source authentication, object identification or case conclusion is made']}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
zip_path=OUT/'wgn-stills-030-057.zip'
with zipfile.ZipFile(zip_path,'x',compression=zipfile.ZIP_DEFLATED) as archive:
    for path in [*sorted(FRAMES.glob('*.png')),OUT/'timestamps.csv',OUT/'manifest.json',contact]:
        archive.write(path,path.relative_to(OUT))
for path in [OUT/'manifest.json',OUT/'timestamps.csv',contact,zip_path,OUT/'intake.py',Path(__file__)]:
    shutil.copy2(path,backup/path.name)
    if digest(path)!=digest(backup/path.name):raise ValueError('Trial-output backup mismatch')
print(json.dumps({'status':'ok','frames':len(rows),'first_seconds':times[0],'last_seconds':times[-1],
    'overview':str(contact),'zip':str(zip_path),'source_unchanged':True,'input_and_output_backups_verified':True}))
