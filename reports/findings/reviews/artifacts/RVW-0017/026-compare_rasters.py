"""Compare decoded embedded scan pixels, without changing originals or filling gaps."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'tools'),str(ROOT/'work/pdf-tools')]
import dossier as d
import pymupdf,numpy as np
ds=d.Dataset(ROOT)
docs={k:pymupdf.open(ds.resolve(ds._verify_asset(k,True)['storage'])) for k in ['AST-0114','AST-0011']}
def raster(doc,n):
 p=doc[n-1]
 parts=[]
 for i in p.get_images(full=True):
  pix=pymupdf.Pixmap(doc,i[0]);a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,pix.n)
  parts.append(a)
 return np.concatenate(parts,axis=0)
out=[]
for new,old in [(2,1),(3,2),(4,5),(5,4),(6,3)]:
 a=raster(docs['AST-0114'],new);b=raster(docs['AST-0011'],old)
 trials=[]
 for k in range(4):
  ar=np.rot90(a,k)
  if ar.shape==b.shape:
   trials.append({'rotation_ccw_degrees':k*90,'different_channel_values':int(np.count_nonzero(ar!=b)),'total_channel_values':int(b.size),'identical':bool(np.array_equal(ar,b))})
 out.append({'official_page':new,'retained_page':old,'official_shape':list(a.shape),'retained_shape':list(b.shape),'official_decoded_sha256':hashlib.sha256(a.tobytes()).hexdigest(),'retained_decoded_sha256':hashlib.sha256(b.tobytes()).hexdigest(),'trials':trials})
path=Path(__file__).parent/'embedded-raster-comparison.json';path.write_bytes(d.json_bytes({'method':'Decode embedded image strips with PyMuPDF Pixmap; concatenate in PDF image order; test four right-angle rotations for equal dimensions and exact decoded channel values. No resizing/OCR/inpainting. This is software pixel equality, not authenticity.','pymupdf':pymupdf.VersionBind,'numpy':np.__version__,'pairs':out}))
print(json.dumps(out))
