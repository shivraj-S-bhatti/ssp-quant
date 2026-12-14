# SSP Quant

**Where does the money come from, what can go wrong, and how would we know if our model helps?**

A question tree for studying quantitative finance. Pick a branch and try answering its first question aloud. Follow the indented questions when you get stuck. Search for a tag like `#volatility` to follow one idea across different branches. **Run** links to working code. Other questions are open for study.

| Start with | Follow the questions into |
|---|---|
| [1 · How does finance make money?](#1-how-does-finance-make-money) | Fees, lending, market making, risk premia and trading |
| [2 · What can go wrong?](#2-what-can-go-wrong) | Nine kinds of risk, stress tests and loss measurement |
| [3 · How does a coin flip lead to option pricing?](#3-how-does-a-coin-flip-lead-to-option-pricing) | Probability, random walks, Brownian motion, Itô calculus and hedging |
| [4 · What should a dealer do with a trade?](#4-what-should-a-dealer-do-with-a-trade) | Pricing, inventory, execution and sequential decisions |
| [5 · Does a forecast have economic value?](#5-does-a-forecast-have-economic-value) | Time series, portfolios, backtests and live evaluation |
| [6 · Can we trust the system?](#6-can-we-trust-the-system) | Financial agents, numerical accuracy and performance |

**First exercise** · A coin pays +$1 or −$1 with equal probability. After 100 flips, your expected gain is zero. Would you take the bet with only $5 in your pocket if you had to stop at zero? [Start with the math](#3-how-does-a-coin-flip-lead-to-option-pricing).

## 1. How does finance make money?

For each branch, identify who pays, what they receive and which cost could wipe out the profit.

- **Who pays for a service?** `#fees`
  - How do advisory fees, underwriting fees, brokerage commissions and asset management fees differ?
    - If assets under management grow while returns trail the benchmark, which party still earns more?
- **How does a bank earn a lending spread?** `#credit` `#rates`
  - What remains of a 7% loan yield after funding at 4%, expected defaults, operating expenses and the cost of capital?
    - What happens if deposits reprice tomorrow but the loan rate is fixed for five years?
- **Why would anyone pay a dealer for immediacy?** `#microstructure`
  - If a dealer buys at 99 and sells at 101, how much of the quoted spread does it actually keep?
    - What if buyers arrive just before good news? How would you measure adverse selection?
    - When can a second client remove the need to trade on an exchange?
- **Which risks earn a premium?** `#carry` `#volatility`
  - What are investors paid to bear when they own equities, lend long, buy illiquid debt or sell options?
    - Why can selling puts look profitable for years and lose it all in a week?
    - How much of a carry trade survives a change in funding costs or exchange rates?
- **Where could an information advantage come from?** `#alpha`
  - When might momentum, reversal or an earnings surprise predict future returns?
    - What was observable before the trade? Could a cheaper factor portfolio reproduce the return?
- **When do two related prices have to converge?** `#arbitrage`
  - Can you lock in a profit using a stock, a call, a put and cash at executable prices?
    - How does that differ from betting that two historically correlated stocks will converge?
    - Could borrow costs or a margin call force you out before convergence?

## 2. What can go wrong?

- **Can a promised payment disappear?**
  - **Credit risk** · How often do borrowers default, how much is outstanding then, and how much can we recover? `#credit`
    - On $100m of exposure, what does a 2% default probability and 40% loss given default imply? What changes at $120m, 8% and 65%?
    - How does estimating lifetime credit losses for CECL differ from stressing bank capital under CCAR?
  - **Counterparty risk** · If a swap dealer fails today, what would it cost to replace the trade?
    - How do netting and collateral change exposure? What if exposure peaks when default is most likely?
- **Can market moves overwhelm the book?**
  - **Market risk** · How much profit or loss comes from the underlying price, volatility, time decay or currency moves? `#volatility`
    - At 95% confidence, how does the loss threshold called value at risk differ from the average loss in the worst 5% of outcomes?
  - **Interest rate risk** · Why can a bond fall even if every coupon gets paid? `#rates`
    - When does duration need a convexity correction? What if only short rates rise?
  - **Concentration risk** · Could 100 different holdings all be the same bet? `#portfolio`
    - Which sector, factor or funding source would expose the common dependency?
- **Can the desk survive long enough to exit?**
  - **Liquidity risk** · Can we sell at the displayed price, and can we fund tomorrow's margin call? `#microstructure`
    - How would you separate market impact from a shortage of cash?
  - **Systemic risk** · How does one firm's forced sale trigger another firm's margin call?
    - When does an individually sensible hedge amplify a market-wide shock?
- **Can the decision process itself fail?**
  - **Operational risk** · What prevents a duplicate fill, a wrong currency or a stale quote from becoming a real position? `#agents`
  - **Model risk** · Which assumption could reverse the decision even if the code is flawless? `#validation`
    - What would happen if clients stopped offsetting orders precisely when markets fell?

<details>
<summary>Check the credit calculation after trying it</summary>

Under the simple scenario assumptions, expected loss is exposure × probability of default × loss given default. The two estimates are $800,000 and $6.24 million. Explain why a fourfold increase in default probability produced a 7.8-fold increase in expected loss.

</details>

## 3. How does a coin flip lead to option pricing?

Follow this branch in order. Each step introduces a problem that the next piece of mathematics helps solve.

1. **Probability** · What outcomes are possible and how likely is each? `#probability`
   - How does a fair coin differ from a fair bet? What changes if heads pays $2 and tails costs $1?
   - If a distress signal fires, how do the default base rate and false alarms affect the probability of default?
2. **Expectation and variance** · If the average gain is zero, how far from zero can you end up?
   - Why do independent variances add? Where does covariance enter when moves are correlated?
3. **Random walks** · What changes when you keep track of the whole path? `#simulation`
   - Why does quadrupling the number of independent flips double the standard deviation?
   - Can two paths finish at the same price while only one hits a bankruptcy barrier?
   - **Run** [10,000 walks at each step count](math/walk.py) with `python3 math/walk.py` on Python 3.10+. Why does the final spread stay near one here?
4. **Brownian motion** · How can we take ever smaller time steps without making all uncertainty vanish? `#volatility`
   - Why scale a step by the square root of elapsed time? What makes increments independent in this model?
   - Which assumptions break during a price gap or a cluster of volatile days?
5. **Stochastic calculus** · How do you accumulate gains when a path has no ordinary slope?
   - If you choose your position before each move, what information can you use? Why would choosing after the move distort the result?
   - Expand (W + h)² − W². Why does the sum of the h² terms survive? How does that produce the extra term in Itô's lemma?
   - [Work through the coin-flip derivation](math/) · [MIT lecture notes on Itô calculus](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ef2c66c8079ba656210ad1fd4a5e2fa8_MIT18_S096F13_lecnote18.pdf)
6. **Asset prices** · Why model proportional changes instead of adding dollar shocks? `#rates`
   - Why does geometric Brownian motion stay positive? Where does the half-variance correction in log returns come from?
7. **No-arbitrage pricing** · Can stock and cash replicate an option in a two-state world? `#arbitrage`
   - Solve for the shares and cash that match both payoffs. Why can the pricing probability differ from your forecast?
   - As trading intervals shrink, how does delta hedging lead to the Black–Scholes equation?
8. **Greeks** · What risk is left after canceling the slope of the option price? `#volatility`
   - Why does a short put require selling shares to hedge? How do gamma, vega and theta affect the next half hour?
   - **Run** [the dealer experiment](hedging/) and explain why a full initial delta hedge can still lose money.

## 4. What should a dealer do with a trade?

- **What exactly did the client request?** `#agents`
  - For a $10m index put, does the amount mean spot notional, strike notional or premium? Which missing terms require clarification?
- **What is a defensible quote?** `#volatility`
  - Why do implied volatilities vary by strike and expiry? How would you detect an impossible option price?
    - What does index volatility reveal about correlations between constituents? How would a dispersion trade express that view?
- **How much inventory should the desk keep?** `#microstructure` `#simulation`
  - Hedge immediately, wait for an offsetting client or hedge part of the exposure?
    - How much execution cost does waiting save? What is the worst loss the desk can tolerate?
    - **Run** [the policy comparison](hedging/experiment.py) · [Inspect the results](hedging/results.json).
- **When is a sequence of decisions worth learning?** `#control`
  - What can the dealer observe, what can it trade, and what happens to leftover inventory at the close?
    - Can a learned policy beat a simple no-trade band after costs on unseen paths?
    - Compare [Deep Hedging](https://arxiv.org/abs/1802.03042), [No-Transaction Band Network](https://arxiv.org/abs/2103.01775) and [PFHedge](https://github.com/pfnet-research/pfhedge).

### A result to challenge

In a simulated $10m index put trade, hedging 85% immediately saved **11.9% in average fees** relative to a full hedge. For that same 85% policy, average loss in the worst 5% of paths rose from **$4,663 to $9,552** when we added a 1% chance of a 3% drop. The assumed limit was $5,000.

We selected the hedge on 50,000 synthetic paths and compared 21 policies on 100,000 fresh paths per scenario. The shock also changed the average return. How would you isolate the effect of jumps while holding expected return fixed?

## 5. Does a forecast have economic value?

- **What could we know at the time?** `#alpha` `#validation`
  - Which [IPO signals](https://github.com/shivraj-S-bhatti/Meridian) were public before the first trade? Which arrived in later revisions?
- **Can we beat a simple forecast?** `#volatility`
  - Does a time-series model beat rolling realized volatility on future dates?
    - If the target is a two-week maximum, what goes wrong when you train on closing values?
- **Does better prediction change the portfolio?** `#portfolio`
  - Compare equal weights, volatility scaling and constrained optimization. Which gains survive turnover, impact and borrowing fees?
    - If the forecast improves but the trade stays the same, how much was the improvement worth?
- **Will it hold up outside the backtest?** `#validation`
  - How would you split overlapping labels, account for failed experiments and reserve a final untouched period?
    - Can you record a prediction before the outcome and score it against an external baseline? [Datasets, competitions and experiment log](research.md)

## 6. Can we trust the system?

- **When should an agent stop and ask?** `#agents`
  - **Run** [the request parser](hedging/rfq.py) on [12 synthetic cases](hedging/cases.json). Which valid requests does its narrow grammar miss?
    - How would you compare it with a language model on unseen wording? What prevents a system that refuses everything from winning?
    - How much more should a wrong notional cost than an unnecessary clarification?
- **Can we trust the numbers?** `#simulation` `#validation`
  - How closely does automatic differentiation agree with [an independent finite-difference check](hedging/check.cjs)?
    - When does rounding overwhelm a smaller step? How would you detect errors concentrated in the tails?
- **Does faster computation improve the decision?** `#control`
  - How should we separate JAX compilation time from steady-state execution and synchronize the measurement?
    - Given another second, would more paths, better inputs or a different policy change the trade?

## Sources and reuse

The initial notes and code were developed with AI assistance. Each study credits the work it builds on. Keep restricted datasets outside Git and document how to obtain them.
