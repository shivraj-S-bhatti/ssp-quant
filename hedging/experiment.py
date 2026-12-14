# /// script
# dependencies = ["jax==0.12.1", "numpy"]
# ///
"""Run with uv run --script experiment.py. All amounts are dealer dollars."""
import json
import numpy as np
import jax
import jax.numpy as j
from jax.scipy.special import ndtr
jax.config.update("jax_enable_x64", True)

S, K, T, VOL, UNITS = 100., 95., .25, .20, 100_000
DT = 30 / (252 * 390)
FEE = .0002
GRID = np.linspace(0, 1, 21)
LIMIT = 5000

def put(s, t):
    width = VOL * j.sqrt(t)
    d = j.log(s/K)/width + width/2
    return K*ndtr(width-d) - s*ndtr(-d)

delta = jax.grad(put)
initial = float(delta(S,T))*UNITS

@jax.jit
def replay(spot, offset, fractions):
    # Hedge a short put with negative shares. At minute 30 either flatten
    # against the second client or bring the residual book to current delta.
    target = j.where(offset, 0., jax.vmap(delta, in_axes=(0,None))(spot,T-DT)*UNITS)
    option = (put(S,T)-put(spot,T-DT))*UNITS
    def one(f):
        shares = initial*f
        fees = FEE*(abs(shares)*S + abs(target-shares)*spot)
        return option + shares*(spot-S) - fees, fees
    return jax.vmap(one)(fractions)

def sample(seed, n, stress):
    rng = np.random.default_rng(seed)
    z = rng.normal(size=n)
    u = rng.random(n)
    width = VOL*np.sqrt(DT)
    spot = S*np.exp(width*z-width**2/2)
    if stress == "gap":
        spot *= np.where(rng.random(n)<.01,.97,1.)
    prob = .6 if stress != "thin" else .1
    return replay(spot,u<prob,GRID)

def summarize(seed,n,stress):
    pnl,fees = map(np.asarray,sample(seed,n,stress))
    tail = -np.partition(pnl,n//20-1,axis=1)[:,:n//20].mean(1)
    diff = pnl-pnl[-1]
    return [dict(fraction=round(float(f),2),mean=p.mean(),fee=c.mean(),es95=e,
                 gain=g.mean(),half95=1.96*g.std(ddof=1)/np.sqrt(n))
            for f,p,c,e,g in zip(GRID,pnl,fees,tail,diff)]

if __name__ == "__main__":
    train = summarize(17,50000,"base")
    pick = min((r for r in train if r["es95"]<=LIMIT),key=lambda r:r["fee"])
    output = dict(put=float(put(S,T)),shares=initial,selected=pick["fraction"],train=train)
    for case in ["base","thin","gap"]:
        output[case]=summarize(83,100000,case)
        print(case, [(r["fraction"],round(r["fee"],1),round(r["es95"]),round(r["gain"],1),round(r["half95"],1)) for r in output[case] if r["fraction"] in (0,1,pick["fraction"])])
    with open("results.json","w") as file:
        json.dump(output,file,indent=2)
