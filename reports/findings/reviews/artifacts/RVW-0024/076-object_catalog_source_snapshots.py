from object_catalog_common import *
import urllib.request
from html.parser import HTMLParser
specs=[('US3421279A','Corrugated building sheet','1969-01-14','Metal building-sheet crests, valleys and sloping webs'),('US4283451A','Light-transmitting roofing and cladding panel','1981-08-11','Rigid plastic corrugations and reflective/transmitting zones'),('US2963816A','Fly swatter','1960-12-13','Molded plastic head and wire handle'),('US2934851A','Fly swatter','1960-05-03','One-piece molded thermoplastic design')]
base=int(ds._id('sources').split('-')[1]);sources=[]
for n,(pat,title,date,scope) in enumerate(specs):
 identifier=f'SRC-{base+n:04}'
 sources.append(row('sources',identifier,creator='United States patent disclosure; Google Patents HTML transcription',title=pat+' — '+title,publication_date=date,event_date='not_applicable',date_precision_json={'publication_date':{'precision':'day','basis':'Google Patents publication metadata and patent description header; third-party representation'},'event_date':{'precision':'not_applicable','basis':'Technical comparison control, not incident record'}},source_locator=f'https://patents.google.com/patent/{pat}/en',access_date='2026-12-31',source_type='Published patent text; dated technical design control',account_status_json={'firsthand':'not_applicable','retrospective':'not_applicable','limits':'Not a witness account. Preincident publication does not establish retail manufacture, sale, local stock or use in the incident.'},retrieval_status='retrieved',inspection_json={'text':'Root and actual separate reviewer read live HTML publication metadata and relevant Definitions/Description paragraphs: '+scope,'linked_media':'Patent figures/PDF drawings not visually inspected; no video/audio linked or acquired','underlying_records':'Historical paper/original patent custody uninspected; HTML snapshot intake to follow','limits':'Third-party HTML transcription; live text checked, no exact incident-object/product match or commercial availability inferred'},completeness='partial',restrictions='Owner and selected reviewers; no publication action authorized',provenance_limits='Primary technical disclosure via third-party HTML. Comparison control only; no link to physical incident object, retailer, purchaser or participant. Figures and exact original-paper state not verified.'))
apply('Register four dated public technical-disclosure controls with actual text-only inspection limits',[create('sources',r) for r in sources])
intake=ROOT/'work/investigators/lead/object-catalog-public-snapshots-2026-12-31';intake.mkdir(parents=True,exist_ok=True)
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[];self.skip=0
 def handle_starttag(self,tag,attrs):
  if tag in ['script','style']:self.skip+=1
 def handle_endtag(self,tag):
  if tag in ['script','style'] and self.skip:self.skip-=1
 def handle_data(self,data):
  if not self.skip and data.strip():self.parts.append(data.strip())
snapshots=[]
for src,spec in zip(sources,specs):
 pat=spec[0];started=d.utcnow();req=urllib.request.Request(src['source_locator'],headers={'User-Agent':'Mozilla/5.0 (archival research source preservation)'})
 with urllib.request.urlopen(req,timeout=45) as resp:body=resp.read();headers=dict(resp.headers.items());url=resp.url;status=resp.status
 file=intake/(pat+'.html')
 with file.open('xb') as stream:stream.write(body)
 acquisition={'requested_url':src['source_locator'],'resolved_url':url,'http_status':status,'headers':headers,'started_at':started,'completed_at':d.utcnow(),**d.hash_file(file)}
 save(pat+'-acquisition.json',acquisition)
 result=ds.ingest(src['id'],file,dict(original_media_history='Current HTML response for third-party patent representation; not historical paper original',digitization_history='Unchanged downloaded HTML before local analysis; historical transcription process unknown',restrictions='Owner and selected reviewers',provenance_limits=src['provenance_limits'],known_edits=[]),'SES-0009')
 asset=result['asset_id'];backup=ds.backup(asset)
 a=ds._verify_asset(asset,True);p=Text();p.feed(ds.resolve(a['storage']).read_text(encoding='utf-8'))
 target=OUT/(pat+'-retained-text.txt');target.write_text('\n'.join(p.parts)+'\n',encoding='utf-8')
 snapshots.append({'patent':pat,'source_id':src['id'],'source_revision':2,'asset_id':asset,'receipt_id':backup['receipt_id'],'url':src['source_locator'],'publication_date':spec[2],'scope':spec[3],'original_sha256':a['sha256'],'text_path':target.relative_to(ROOT).as_posix(),**d.hash_file(target),'processing':'Python standard-library HTMLParser handle_data; skip script/style; join nonblank stripped text nodes; no OCR or generative content','processed_at':d.utcnow()})
 save('public-source-snapshots.json',snapshots)
 print(json.dumps({'source':src['id'],'asset':asset,'backup':backup['receipt_id'],'patent':pat}),flush=True)
