# From coin flips to stochastic calculus

Start with a fair coin. Heads adds a dollar and tails takes one away. After four independent flips, your expected gain is zero. How far from zero do you typically end up?

## Why time has a square root

Each flip has variance 1. Independent variances add, so four flips give variance 4 and standard deviation 2 dollars. The largest possible gain is 4 dollars. The standard deviation measures spread, not the largest gain.

### Try it before reading on

After 100 flips the standard deviation is 10 dollars. If you want the same total spread with 400 flips, what should each flip pay?


Half a dollar. The variance becomes 400 × 0.5² = 100. Split one year into n equal intervals. Steps of ±1/√n keep the final variance at 1. The limit of this rescaled random walk gives Brownian motion, written W.

## What breaks in ordinary calculus?

For a smooth path, n moves of size 1/n have squared moves summing to 1/n. That disappears as n grows. For our random walk, n squared moves of size 1/n add up to 1. The second-order term survives.

Take a square. The exact change is (W + h)² − W² = 2Wh + h². In the Brownian limit, the sum of h² over a time interval approaches its length. That is the reason for the extra dt term in d(W²) = 2W dW + dt. This is a statement about accumulated changes, not the size of every individual move.

## Why an options dealer cares

An option price curves as the stock moves. Delta is the slope and gamma is the curvature. Hedging the slope still leaves approximately half the gamma times the squared stock move, alongside the effect of time passing. A dealer short a vanilla put has negative gamma. Either direction of a large move can hurt after the initial delta hedge.

At 20% annual volatility, the model's 30-minute log-return standard deviation is 0.20 × √(30 / (252 × 390)), about 0.35%. For two hours, it doubles. Try explaining why before opening [the hedging experiment](../hedging/).

## Sources

- [MIT OpenCourseWare, Topics in Mathematics with Applications in Finance, Lecture 18, Itō Calculus](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ef2c66c8079ba656210ad1fd4a5e2fa8_MIT18_S096F13_lecnote18.pdf)
- Local exercise in math/walk.py and implementation in hedging/experiment.py
