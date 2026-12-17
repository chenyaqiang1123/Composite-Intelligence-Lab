"""Synthetic paired experiment. Common-shock coupling preserves marginal accuracy.
All policies have the same per-task cost ceiling; unused budget is allowed.
"""
import random, statistics, json, math
from experiment import MODELS

def run(seed=42,n=5000,rho=0.,overhead=.5,budget=14.,routing_error=.1,fa=.05,fr=.05):
    rng=random.Random(seed); rows={k:[] for k in ('general','random','routed','oracle_route','cascade')}
    for _ in range(n):
        task=rng.choice(('code','vision','reason')); common=rng.random(); shock=rng.random(); independent=[rng.random() for _ in MODELS]; route=rng.random(); rand=rng.randrange(3); verify=rng.random()
        ok=[(common if shock<rho else u)<m.accuracy[task] for u,m in zip(independent,MODELS)]
        best=max(range(3),key=lambda i:MODELS[i].accuracy[task]); chosen=(best+1)%3 if route<routing_error else best
        def record(key,i,extra=0,retry=False):
            m=MODELS[i]; cost=m.cost+extra+(MODELS[0].cost if retry else 0); latency=m.latency+extra+(MODELS[0].latency if retry else 0)
            rows[key].append((bool(ok[0] if retry else ok[i]) if cost<=budget else False,min(cost,budget) if cost<=budget else 0,latency if cost<=budget else 0,cost>budget))
        record('general',0); record('random',rand,overhead); record('routed',chosen,overhead); record('oracle_route',best,overhead)
        accepted=verify>=fr if ok[chosen] else verify<fa
        retry=chosen!=0 and not accepted and MODELS[chosen].cost+2*overhead+MODELS[0].cost<=budget
        record('cascade',chosen,2*overhead if chosen!=0 else overhead,retry)
    return {k:dict(success=sum(r[0] for r in v)/n,cost=sum(r[1] for r in v)/n,latency=statistics.mean(r[2] for r in v),abstain=sum(r[3] for r in v)/n) for k,v in rows.items()}

def sweep():
    out=[]
    for budget in (10,14,20):
        for rho in (0,.5,1):
            for overhead in (.25,1,3):
                runs=[run(seed=s,rho=rho,overhead=overhead,budget=budget) for s in range(10)]
                means={k:{m:statistics.mean(r[k][m] for r in runs) for m in runs[0][k]} for k in runs[0]}
                diffs=[r['cascade']['success']-r['general']['success'] for r in runs]; d=statistics.mean(diffs); half=2.262*statistics.stdev(diffs)/math.sqrt(len(diffs))
                out.append(dict(budget=budget,rho=rho,overhead=overhead,metrics=means,delta=d,ci95=[d-half,d+half]))
    return out
if __name__=='__main__': print(json.dumps(sweep(),indent=2))
