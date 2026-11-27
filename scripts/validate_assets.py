from pathlib import Path
import json, math, re, subprocess, sys, xml.etree.ElementTree as ET
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
config=json.loads((ROOT/'config/profile.json').read_text(encoding='utf-8-sig'))
data_path=ROOT/'assets/data/attention.json'
data=json.loads(data_path.read_text(encoding='utf-8'))
assert config['name'] and config['role'] and '@' in config['email']
assert all(p['name'] and p['url'].startswith('https://github.com/') for p in config['projects'])
n=len(data['tokens']); A=data['attention']; Q=data['q']; K=data['k']; V=data['v']
assert len(A)==n and len(Q)==len(K)==len(V)==n
for i,row in enumerate(A):
    assert len(row)==n and all(math.isfinite(x) and x>=0 for x in row)
    assert abs(sum(row)-1)<1e-12
    assert all(row[j]==0 for j in range(i+1,n))
    scores=[sum(a*b for a,b in zip(Q[i],K[j]))/math.sqrt(len(Q[i])) for j in range(i+1)]
    exps=[math.exp(x-max(scores)) for x in scores]
    for j in range(i+1): assert abs(row[j]-exps[j]/sum(exps))<1e-12
    for d in range(len(V[0])):
        assert abs(data['output'][i][d]-sum(row[j]*V[j][d] for j in range(n)))<1e-12
assert abs(sum(x[1] for x in data['generation']['candidates'])-1)<1e-12
before=data_path.read_text(encoding='utf-8')
subprocess.run([sys.executable,str(ROOT/'scripts/generate_data.py')],check=True)
assert data_path.read_text(encoding='utf-8')==before, 'Synthetic fixture generation changed'
ET.parse(ROOT/'assets/hero.svg')
readme=(ROOT/'README.md').read_text(encoding='utf-8')
for target in re.findall(r'\]\(([^)]+)\)',readme):
    if not re.match(r'^(https?://|mailto:|#)',target):
        path=target.split('#')[0]
        assert (ROOT/path).exists(), f'Missing link: {target}'
assert config['name'] in readme and config['email'] in readme
generated_before={name:(ROOT/name).read_text(encoding='utf-8') for name in ['README.md','assets/hero.svg']}
import importlib.util
spec=importlib.util.spec_from_file_location('profile_generator',ROOT/'scripts/generate_assets.py')
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
module.write_svg(); module.readme()
assert all((ROOT/name).read_text(encoding='utf-8')==contents for name,contents in generated_before.items()), 'README or hero is out of sync with config'
with Image.open(ROOT/'assets/attention.gif') as im:
    assert im.n_frames>=75 and im.info.get('loop')==0
    assert im.size==(1100,620)
    duration=0
    for i in range(im.n_frames):
        im.seek(i); duration+=im.info.get('duration',0)
    assert duration==18000, duration
assert (ROOT/'.github/workflows/validate.yml').exists()
print('PASS: configuration, links, SVG, looping GIF, synthetic attention, mask, AV and deterministic data')
