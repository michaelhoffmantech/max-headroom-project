"""Reproduce unchanged-input page renders and conservative image checks.
Run: python analysis/records/fbi-release-comparison-2026-12-26/render_compare.py --output work/fbi-reproduction
"""
from pathlib import Path
import sys,argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'tools'),str(ROOT/'work/pdf-tools')]
import dossier as d
import pymupdf
p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args()
out=ROOT/args.output;out.mkdir(parents=True,exist_ok=False)
ds=d.Dataset(ROOT)
manifest={'created_at':d.utcnow(),'method':'Mechanical render of every PDF page, 160dpi RGB alpha=False; unchanged originals; no enhancement or OCR', 'python':sys.version,'pymupdf':pymupdf.VersionBind,'renderer_selection':'Poppler pdftoppm unavailable on PATH; existing local PyMuPDF dependency used','items':[]}
for identifier in ['AST-0114','AST-0011','AST-0012']:
    a=ds._verify_asset(identifier,True)
    doc=pymupdf.open(ds.resolve(a['storage']))
    item={'asset_id':identifier,'input':a['storage'],'input_sha256':a['sha256'],'page_count':len(doc),'pdf_metadata':doc.metadata,'pages':[]}
    for n,page in enumerate(doc):
        target=out/f'{identifier}-page-{n+1}.png'
        pix=page.get_pixmap(dpi=160,alpha=False);pix.save(target)
        text=page.get_text();textfile=out/f'{identifier}-page-{n+1}-embedded-text.txt';textfile.write_text(text,encoding='utf-8')
        imgs=[]
        for info in page.get_images(full=True):
            image=doc.extract_image(info[0]);imgs.append({'xref':info[0],'width':image.get('width'),'height':image.get('height'),'extension':image.get('ext'),'image_bytes_sha256':hashlib.sha256(image['image']).hexdigest()})
        item['pages'].append({'number':n+1,'rect':list(page.rect),'rotation':page.rotation,'render':target.relative_to(ROOT).as_posix(),'render_hash':d.hash_file(target),'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),'pixel_size':[pix.width,pix.height],'embedded_text_path':textfile.relative_to(ROOT).as_posix(),'embedded_text_hash':d.hash_file(textfile),'embedded_text_characters':len(text),'images':imgs})
    manifest['items'].append(item)
(out/'manifest.json').write_bytes(d.json_bytes(manifest))
print(json.dumps({'output':str(out),'page_count':sum(i['page_count'] for i in manifest['items'])}))
