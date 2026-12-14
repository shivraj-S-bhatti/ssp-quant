# How much should a dealer hedge?

From the hedging directory run the following commands.

    uv run --script experiment.py
    npm ci --ignore-scripts
    node check.cjs
    python3 rfq.py

A dealer sells 100,000 synthetic European put units at spot 100, strike 95, three months remaining and 20% volatility. Carry is zero. Choose a fraction of the initial delta hedge. After 30 minutes, flatten it if an offsetting trade arrives, otherwise trade to the new delta. Each stock trade costs two basis points. We mark the option at unchanged volatility.

On 50,000 calibration paths we minimized fees subject to a $5,000 limit on average loss in the worst 5% of paths. We froze the choice and tested 21 policies on the same 100,000 new paths per scenario. The offset probability is 60% in the base case and 10% in thin flow. Jump stress adds a 1% chance of a 3% drop to the base model, changing drift too.

| Hedge | Mean base fees | Base tail loss | Jump tail loss |
|---|---:|---:|---:|
| 85% | $813 | $4,663 | $9,552 |
| Full | $924 | $1,976 | $4,874 |

The calculation uses unrounded values for percentage savings. The inputs are synthetic. Grid search over one decision gives no evidence of live profitability or learned control. The separate request parser has twelve authored examples in cases.json.

## Credits

[JAX](https://github.com/jax-ml/jax) computes the hedge by automatic differentiation. Matt Loppatto’s [black-scholes](https://www.npmjs.com/package/black-scholes) supplies an independent price and finite-difference check. [Bühler et al., Deep Hedging](https://arxiv.org/abs/1802.03042) and [Imaki et al., No-Transaction Band Network](https://arxiv.org/abs/2103.01775) motivate the cost question. This AI-assisted exercise uses a simpler fixed grid.
