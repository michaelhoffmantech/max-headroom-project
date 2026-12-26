from fbi_comparison_session import *
ids=d.load_json(OUT/'assignment-ids.json')
url=ds.records()[ids['sources']][1]['source_locator']
intake=ROOT/'work/investigators/lead/fbi-release-comparison-2026-12-26'
intake.mkdir(parents=True,exist_ok=True)
started=d.utcnow()
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (public archival document comparison)'})
with urllib.request.urlopen(req,timeout=60) as response:
    content=response.read()
    headers=dict(response.headers.items())
    receipt={'requested_url':url,'resolved_url':response.url,'status':response.status,'headers':headers,'started_at':started,'completed_at':d.utcnow()}
assert content.startswith(b'%PDF-'), 'Downloaded response is not a PDF'
file=intake/'fbi-vault-max-headroom.pdf'
with file.open('xb') as stream:stream.write(content)
receipt.update(d.hash_file(file));save('acquisition.json',receipt)
result=ds.ingest(ids['sources'],file,dict(original_media_history='Downloaded directly from the official FBI Vault HTTPS endpoint; earlier scan/custody history not established',digitization_history='Unchanged PDF response bytes; no processing before protection',restrictions='Owner and selected reviewers; no external publication',provenance_limits='Official-host download; completeness and relation to retained copies await page inspection',known_edits=[]),ids['sessions'])
save('ingest-result.json',result)
asset=result['asset_id'];ids['asset']=asset;save('assignment-ids.json',ids)
save('original-backup-result.json',ds.backup(asset))
search=row('searches',ds._id('searches'),question='Retrieve the official PDF for a protected page comparison',repository='FBI Vault',exact_query='GET '+url,filters_json={},executed_at=started,coverage='Exact previously discovered PDF endpoint only; unchanged response acquired; no wider repository search',useful_source_ids_json=[ids['sources']],unsuccessful_results_json=[],access_barriers_json=[],cycle_id=ids['cycles'])
src=ds.records()[ids['sources']][1]
apply('Register actual direct retrieval and protected comparison inputs',[create('searches',search),update('sources',ids['sources'],retrieval_status='retrieved'),update('cycles',ids['cycles'],search_ids=[search['id']],input_assets=[{'id':asset,'revision':1},{'id':'AST-0011','revision':1},{'id':'AST-0012','revision':1}])])
save('analysis-start-result.json',ds.start_analysis(ids['cycles']))
print(json.dumps(ids))
