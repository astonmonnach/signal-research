"""What the D4 realistic set (score 3 + own volume 2x) would have earned: equal slots, 10-day holds, by cost. In sample. Run from the repo root."""
import pandas as pd, numpy as np, re
t = pd.read_csv("research/domino/d4_trades.csv", dtype={"sic": str})
x = t[(t.score == 3) & (t.relvol >= 2)].copy().sort_values(["d", "ticker"])
print("trades", len(x), "dates", x.date.min(), x.date.max(), "stocks", x.ticker.nunique(), "signal days", x.d.nunique())
r = x.c10
print("mean %.3f median %.3f win %.3f sd %.3f min %.2f max %.2f" % (r.mean(), r.median(), (r>0).mean(), r.std(), r.min(), r.max()))
print("avg win %.3f avg loss %.3f" % (r[r>0].mean(), r[r<=0].mean()))
print("missing c10", r.isna().sum())
s = r.sort_values(ascending=False)
for k in (1,3,5,10): print("mean without best", k, "%.4f" % s.iloc[k:].mean())
print("share of total gain from best 10: %.2f" % (s.iloc[:10].sum()/r.sum()))
print(x.sort_values("c10", ascending=False)[["date","ticker","c10","ctl_c10"]].head(10).to_string(index=False))
x["h"]=x.date.str[:4]+np.where(x.date.str[5:7].astype(int)<=6,"H1","H2")
print(x.groupby("h").agg(n=("c10","size"),mean=("c10","mean"),med=("c10","median"),win=("c10",lambda v:(v>0).mean()),edge=("c10",lambda v:0)).to_string())
print("per half mean edge:"); print((x.c10-x.ctl_c10).groupby(x.h).mean().round(4).to_string())
print("clusters by signal day: mean of day means %.4f" % x.groupby("d").c10.mean().mean())
yrs=(508-37-0)/252
T=x.d.max()-x.d.min(); print("span days",T)
# account simulation: equal slots, N slots, each 1/N of current equity, skip when full; entry d+1 open, exit close d+10
def sim(N, cost, seed=None, start=193., fixed=0.0, order=None):
    eq_c, eq = start, start; openp=[]; n=0; skipped=0; peak=start; dd=0
    z = x.sample(frac=1, random_state=seed).sort_values("d", kind="stable") if seed is not None else x
    cash=start
    ev={}
    for q in z.itertuples(): ev.setdefault(q.d,[]).append(q)
    for d in range(int(x.d.min()), int(x.d.max())+12):
        for p in [p for p in openp if p[0]==d]:
            cash+=p[1]*(1+p[2]-cost)-fixed; openp.remove(p)
        tot=cash+sum(p[1] for p in openp); peak=max(peak,tot); dd=max(dd,1-tot/peak)
        for q in ev.get(d,[]):
            if len(openp)>=N or not np.isfinite(q.c10): skipped+=1; continue
            amt=min(tot/N,cash)
            if amt<=0: continue
            cash-=amt; openp.append((d+10,amt,q.c10)); n+=1
    tot=cash+sum(p[1] for p in openp)
    return tot/start-1, dd, n
years=(x.d.max()-x.d.min()+10)/252
print("years %.2f"%years)
for N in (1,2,3,5,10):
    for c in (0.0,0.01,0.02,0.035):
        v=[sim(N,c,seed=k) for k in range(300)]
        a=np.array([(1+q[0])**(1/years)-1 if q[0]>-1 else -1 for q in v]); dd=np.array([q[1] for q in v]); n=np.mean([q[2] for q in v])
        print(f"slots {N:2d} cost {c:.1%}: a year median {np.median(a):+.1%} (5-95% {np.percentile(a,5):+.0%} to {np.percentile(a,95):+.0%}) maxDD {np.median(dd):.0%} trades/yr {n/years:.0f}")
print("\n--- controls and haircuts")
print("control mean c10 %.4f" % x.ctl_c10.mean(), "edge %.4f" % (x.c10-x.ctl_c10).mean())
# block bootstrap of mean by day-cluster (week blocks)
rng=np.random.default_rng(1); g=x.groupby(x.d//5).c10.apply(list).tolist()
bs=[np.mean([v for k in rng.integers(0,len(g),len(g)) for v in g[k]]) for _ in range(5000)]
print("mean 95%% range %.4f to %.4f; share of draws with mean>1%%: %.2f; >3.5%%: %.2f"%(np.percentile(bs,2.5),np.percentile(bs,97.5),np.mean(np.array(bs)>.01),np.mean(np.array(bs)>.035)))
edge=(x.c10-x.ctl_c10).mean(); base=x.c10.copy()
for lab,h in (("half the edge",edge/2),("best trade removed",None)):
    if h is None:
        y=base.copy(); y[y.idxmax()]=np.nan; x["c10"]=y; x=x.dropna(subset=["c10"])
    else: x["c10"]=base-h
    for N,c in ((5,.01),(5,.02),(5,.035)):
        v=[sim(N,c,seed=k) for k in range(300)]; a=np.array([(1+q[0])**(1/years)-1 for q in v])
        print(lab,"slots",N,"cost",c,"a year median %+.1f%% (%+.0f to %+.0f)"%(100*np.median(a),100*np.percentile(a,5),100*np.percentile(a,95)))
    if h is not None: x["c10"]=base
