"""Synthetic, paired experiment; no real model calls or measured model performance."""
import random, json, statistics
from dataclasses import dataclass
@dataclass(frozen=True)
class Model:
    name: str
    cost: float
    latency: float
    accuracy: dict
MODELS = [Model('general', 10, 5, {'code':.90,'vision':.88,'reason':.95}), Model('code', 3, 2, {'code':.94,'vision':.35,'reason':.60}), Model('vision', 2, 1, {'code':.35,'vision':.95,'reason':.50})]

def run(seed=42,n=10000, routing_error=.1, false_accept=.05, false_reject=.05, overhead=.5):
    rng=random.Random(seed); rows={k:[] for k in ['general','specialist','cascade']}
    for _ in range(n):
        task=rng.choice(['code','vision','reason']); u=[rng.random() for _ in MODELS]; route=rng.random(); verify=rng.random()
        chosen={'code':1,'vision':2,'reason':0}[task]
        if route<routing_error: chosen=(chosen+1)%len(MODELS)
        outcomes=[x<m.accuracy[task] for x,m in zip(u,MODELS)]
        g=MODELS[0]; m=MODELS[chosen]; ok=outcomes[chosen]
        rows['general'].append((outcomes[0],g.cost,g.latency))
        rows['specialist'].append((ok,m.cost+overhead,m.latency+overhead))
        accepted=verify >= false_reject if ok else verify < false_accept
        retry=chosen!=0 and not accepted
        rows['cascade'].append((outcomes[0] if retry else ok,m.cost+overhead+(g.cost if retry else 0),m.latency+overhead+(g.latency if retry else 0)))
    return {k:{'success_rate':round(sum(x[0] for x in v)/n,4),'cost_per_success':round(sum(x[1] for x in v)/max(1,sum(x[0] for x in v)),4),'mean_latency':round(statistics.mean(x[2] for x in v),4),'p95_latency':sorted(x[2] for x in v)[int(.95*(n-1))]} for k,v in rows.items()}
if __name__=='__main__':
    print(json.dumps({str(e):run(routing_error=e) for e in [0,.1,.3,.5]},indent=2))
