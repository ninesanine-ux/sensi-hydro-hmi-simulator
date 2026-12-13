import json
t=open('src_template.html').read()
A=json.load(open('assets.json'))
img={k:v for k,v in A.items() if isinstance(v,str) or k=='padwh'}
out=t
for k in ['lock','timer','heater','lv_l','pad','logo_sensi','logo_sangchai_w','logo_sangchai']:
    out=out.replace(f'__{k}__',A[k])
out=out.replace('__IMG__',json.dumps(img))
for k in ['up','lt','rt','dn']:
    out=out.replace(f'__SEC_{k.upper()}__',json.dumps(A['sec_'+k+'_pos']))
open('sim.html','w').write(out); print(len(out))
