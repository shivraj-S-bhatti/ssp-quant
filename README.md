# SSP Quant

Open research in quantitative finance and financial mathematics. Each study starts with a question, makes a prediction and gives you a way to rerun the calculation and challenge the assumptions.

## Start here

| Question | Work so far | Try next |
|---|---|---|
| [Why does volatility scale with the square root of time?](math/) | A coin-flip simulation connects variance to Brownian motion and Itô calculus. | Run `python3 math/walk.py` with Python 3.10+. Predict the spread before each run. |
| [How much should an options dealer hedge immediately?](hedging/) | A Python/JAX simulation compares 21 hedge fractions using identical market paths. | Make offsetting orders scarce during selloffs. |
| [Which trade requests can a program interpret safely?](hedging/rfq.py) | A strict parser routes 12 synthetic examples to simulation, manual review or clarification. | Evaluate new phrasings with a separate test set and count costly errors. |

## A result worth challenging

In a simulated $10 million equity index put trade, hedging 85% immediately saved 11.9% in average execution fees compared with hedging fully. The average loss in the worst 5% of paths rose from $4,663 to $9,552 for that policy when we introduced a 1% chance of a 3% drop. The desk's assumed risk budget was $5,000.

The [experiment](hedging/experiment.py) selects a policy on 50,000 simulated paths and evaluates it on 100,000 fresh paths per scenario. [Results](hedging/results.json) include the full grid. These estimates describe the simulation. Historical validation remains open.

## Research agenda

- **Forecasting and time series.** Can a volatility forecast beat a rolling baseline on unseen dates? Compare errors by market regime.
- **Portfolio construction.** Does diversification survive a sudden rise in correlations? Compare equal weights with volatility scaling after turnover costs.
- **Credit risk.** How does expected exposure change when default risk rises with exposure? Start with a small synthetic portfolio and explicit netting assumptions.
- **Market microstructure and control.** When does a sequential hedging policy beat a simple trading threshold after costs?
- **Empirical asset pricing.** Which IPO signals were observable before the first trade? Related work lives in [Meridian](https://github.com/shivraj-S-bhatti/Meridian).

[Datasets, competitions and experiment log](research.md)

## Reuse and attribution

The initial code and notes were developed with AI assistance. Each study credits the papers and software it builds on. Keep raw data subject to redistribution restrictions outside Git and document how to obtain it.
