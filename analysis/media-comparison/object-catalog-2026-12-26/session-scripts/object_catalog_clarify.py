from object_catalog_common import *
f=ds.records()['FND-0003'][1]
refs=copy.deepcopy(f['claims'])
for ref in refs:
 if ref['id']=='CLM-0029':ref['revision']=2
apply('Clarify separate reviewer question: same visible category at two moments does not establish one continuous physical item',[update('claims','CLM-0029',proposition='Can-shaped cylindrical-object appearances are visible beside the head and later below the face in the inspected denser WTTW frames; physical sameness across moments is unestablished.'),update('findings','FND-0003',claims=refs)])
print('Refreshed CLM0029r2 and FND0003r2; all report/catalog/source bytes unchanged')
