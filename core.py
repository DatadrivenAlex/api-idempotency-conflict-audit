import hashlib, json
from collections import defaultdict

def calculate(data):
    keys=defaultdict(lambda:defaultdict(list))
    for i,r in enumerate(data['requests']):
        tenant=r['tenant']; key=r['key']
        if not isinstance(tenant,str) or not tenant or not isinstance(key,str) or not key: raise ValueError('tenant and key required')
        canonical=json.dumps(r['body'],sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
        digest=hashlib.sha256(canonical.encode()).hexdigest()
        keys[(tenant,key)][digest].append(i)
    conflicts=[]
    for (tenant,key), variants in sorted(keys.items()):
        if len(variants)>1:
            conflicts.append({'tenant':tenant,'key':key,'variants':[{'sha256':h,'indices':v} for h,v in sorted(variants.items())]})
    return {'request_count':len(data['requests']),'conflicts':conflicts}
