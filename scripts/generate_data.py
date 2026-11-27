from pathlib import Path
import json, math
ROOT = Path(__file__).resolve().parents[1]
tokens = ["attention", "is", "all", "you", "need"]
q = [[1.0, .2], [.4, 1.3], [.7, 1.1], [.5, 1.5], [.9, .7]]
k = [[1.0, .1], [.2, 1.6], [.6, .6], [.5, .9], [.8, .4]]
v = [[.2, .8], [.9, .3], [.5, .6], [.7, .4], [.4, .9]]
scores = [[sum(a*b for a,b in zip(qi,kj))/math.sqrt(2) if j <= i else None
           for j,kj in enumerate(k)] for i,qi in enumerate(q)]
attention=[]
for row in scores:
    maximum=max(x for x in row if x is not None)
    exps=[math.exp(x-maximum) if x is not None else 0.0 for x in row]
    total=sum(exps)
    attention.append([x/total for x in exps])
out=[[sum(attention[i][j]*v[j][d] for j in range(len(tokens))) for d in range(2)] for i in range(len(tokens))]
data={"version":1,"kind":"synthetic illustrative example","tokens":tokens,"q":q,"k":k,"v":v,
      "attention":attention,"output":out,"generation":{"kind":"separate toy illustration",
      "candidates":[[".",.48],["!",.27],["today",.16],["other",.09]]}}
(ROOT/'assets/data/attention.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
