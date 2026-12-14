# Datasets, competitions and experiment log

| Research question | Starting point | Evaluation |
|---|---|---|
| How high will implied volatility rise? | [Cboe historical indices](https://www.cboe.com/tradable-products/vix/vix-historical-data) and [Metaculus VIX example](https://www.metaculus.com/questions/46015/what-will-the-vix-maximum-be-in-these-q4-2026-periods/) | Match the question's time window and use highs for intraday maxima. |
| Do equity signals generalize? | [Numerai tournament](https://docs.numer.ai/) | Keep validation dates separate from live rounds and measure scores across rounds. |
| Can automated forecasts beat a baseline? | [Metaculus FutureEval example](https://www.metaculus.com/tournament/fall-futureeval-2026/) | Record prediction time, information cutoff, comparison forecast and eventual score. |

These are research leads. No competition submissions are recorded.

## Experiment log

| Date | Study | Evidence | Open problem |
|---|---|---|---|
| 2026-12-14 | [Random walks](math/) | Simulated 10,000 walks at each of five step counts. Final standard deviation stayed near one. | Compare with fixed step sizes. |
| 2026-12-14 | [Hedge timing](hedging/) | [Synthetic results](hedging/results.json) | Separate jump risk from the negative drift introduced by the shock. |

For each new study, record the hypothesis before running it, data provenance, baseline, reproduction command, measured result and strongest reason the conclusion might fail.
