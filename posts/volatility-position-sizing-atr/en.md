One lot of gold on a quiet Tuesday and one lot of gold on the day of a central-bank surprise are the same order size, but they are not the same bet. Markets do not move at a constant speed, so a position size that ignores volatility quietly changes your risk from one trade to the next. This post looks at how volatility-adjusted sizing works, what the Average True Range (ATR) has to do with it, and what it can and cannot fix, with a simulation you can check.

## Volatility comes in clusters

If price moved by the same amount every day, a fixed lot size and a fixed stop in pips would be fine. It doesn't. One of the best-documented facts about markets is that volatility clusters: calm days tend to follow calm days, and wild days tend to follow wild days. Rama Cont's survey of the statistical properties of asset returns lists volatility clustering and heavy tails among the "stylized facts" that show up across stocks, indexes, currencies and commodities.

For a trader, this has two consequences:

- **The same stop means different things.** A 2% stop is wide when the market moves 0.5% a day and tight when it moves 2% a day.
- **The same lot means different risk.** Your exposure per lot stays fixed while the market's daily swing triples.

Volatility-adjusted sizing tries to keep the risk of each trade constant by measuring the market's current speed and scaling the stop and the size to it.

## ATR: a ruler for the market's current speed

The Average True Range was introduced by J. Welles Wilder in 1978. The true range of a bar is the largest of three distances: high minus low, high minus the previous close, and the previous close minus low. The last two capture gaps. ATR is an average of the true range, usually over 14 bars.

The common recipe has two steps:

1. **Set the stop in ATR units**, for example 2 × ATR from the entry. The stop widens when the market gets wild and tightens when it calms down.
2. **Size the position from the stop distance** so that a stopped trade loses a fixed share of the account:

> Position size = (account equity × risk %) ÷ (stop distance × value per unit)

With a $10,000 account, 1% risk and a stop that is worth $50 per lot, the size is $100 ÷ $50 = 2 lots. If ATR doubles, the stop doubles and the size halves, so the planned loss is still $100.

## The quiet problem with a fixed lot

A fixed lot size has a second flaw that has nothing to do with the market: your account changes, the lot doesn't. Take a lot size chosen so that a stop costs 1% of a $10,000 account. As the account moves, the same lot risks:

| Account change since you chose the lot | Risk per trade with the same lot |
|---|---|
| −50% | 2.00% |
| −30% | 1.43% |
| −20% | 1.25% |
| −10% | 1.11% |
| +50% | 0.67% |
| +100% | 0.50% |

A fixed lot takes more risk exactly when the account is down and less when it is up. Sizing from current equity (fixed-fractional sizing) removes this drift. Sizing from volatility removes the other one.

## A simulation: three ways to size the same trades

> **Hypothetical simulation.** 1,000 synthetic price histories of 2,520 trading days (about 10 years each). Volatility switches between a calm regime (0.6% a day) and a stormy one (1.8% a day), with spells lasting 60 days on average, and moves have heavy tails. Stops and targets are checked 8 times a day and fill at the first check past them, so jumps can overshoot. Entries are coin flips, so **no method has an edge**. The target is twice the stop distance, and a trade that hits neither within 30 days is closed. No costs.

We compared three methods on the same price paths:

- **A, fixed lot:** stop 2% from entry, lot sized once so that the stop costs 1% of the starting account.
- **B, 1% risk, fixed stop:** stop 2% from entry, size recalculated from current equity for every trade.
- **C, 1% risk, ATR stop:** stop 2 × ATR(14) from entry (a close-to-close version of ATR), size from current equity and the stop distance.

### How the stop behaves

| Stop rule | Median holding time, calm / stormy | Trades closed within 2 days, calm / stormy | Trades timed out after 30 days, calm / stormy |
|---|---|---|---|
| Fixed 2% stop (A and B) | 15 / 3 days | 2.7% / 39.7% | 20.4% / 1.4% |
| 2 × ATR stop (C) | 5 / 4 days | 24.6% / 34.2% | 1.7% / 4.2% |

With the fixed stop, the same strategy becomes two different strategies: in calm spells it rarely reaches its stop or target and one trade in five simply runs out of time; in stormy spells four trades in ten are over within two days. The ATR stop keeps the trade's behaviour much closer across regimes. To do that, method C traded a median position of 1.07 times equity in calm spells and only 0.41 times equity in stormy ones.

### What a trade costs you

| Method | Spread of trade results (std. dev., % of equity), calm / stormy | Losses larger than 1.5% of equity, calm / stormy | Worst single loss, calm / stormy |
|---|---|---|---|
| A, fixed lot | 1.61% / 2.98% | 13.3% / 22.9% | 10.8% / 86.7% |
| B, 1% risk, fixed stop | 1.42% / 1.68% | 3.4% / 10.8% | 9.7% / 13.2% |
| C, 1% risk, ATR stop | 1.66% / 1.65% | 8.7% / 10.1% | 12.7% / 14.3% |

Four things stand out:

- **Only the ATR method kept risk steady.** The spread of trade results was practically identical in calm and stormy spells for C, while it was 1.85 times larger in stormy spells for the fixed lot.
- **The fixed lot is the worst of both worlds.** It had the most losses above 1.5% and the deepest tail: in one history the account had shrunk so far that a single trade cost 86.7% of what was left. Its 95th-percentile maximum drawdown was 67.0%, against 53.9% for B and 52.3% for C.
- **ATR lags.** C's calm-spell losses above 1.5% (8.7%) are higher than B's (3.4%). The reason is the 14-day average: when a calm spell turns stormy, the ATR is still small for a while, the stop is tight, the size is large and the first big moves jump past the stop. Any volatility estimate looks backward.
- **No method created an edge.** The average result per trade was within ±0.004% of zero for all three, and the median maximum drawdown was about 30% in every case. Sizing decides how the risk is spread, not whether the strategy makes money.

## What the research says

Volatility scaling is not just a retail rule of thumb. Alan Moreira and Tyler Muir found that portfolios that take less risk when volatility is high earned higher Sharpe ratios for the stock market, several equity factors and the currency carry trade, because changes in volatility were not matched by proportional changes in expected returns. Campbell Harvey and co-authors at Man Group studied volatility targeting across more than 60 assets with daily data starting as early as 1926. They found higher Sharpe ratios for risk assets such as equities and credit, a negligible effect for bonds, currencies and commodities, and a consistent reduction in the likelihood of extreme returns across their assets.

The fair reading of both papers: volatility scaling reliably makes risk more even, and sometimes, in some assets, it also improves risk-adjusted returns. It is not a source of edge you can count on everywhere.

## Practical checklist

- **Size from the stop, not from habit.** Decide the risk percentage first, then let the stop distance set the lot size.
- **Put the stop where the market's noise is.** A stop measured in ATR units adapts; a stop in fixed pips does not.
- **Remember that a stop is not a guaranteed price.** Gaps and fast moves fill beyond it. In our simulation, even the best method had single losses above 12% of equity at a planned 1%.
- **Watch the lag.** After a sudden jump in volatility, ATR understates the new risk for days. Some traders also cap the size when ATR is unusually low.
- **Check the minimum lot.** On a small account with a wide ATR stop, the broker's smallest lot can already exceed your risk budget.
- **Backtest the sizing you will trade.** A backtest with a fixed lot tells you little about a live bot that sizes from volatility, and the reverse.

In Period Trader, backtests and bots size each trade from the stop distance so that a stopped trade loses about the risk percentage you choose (1% by default), and many of the built-in strategies place that stop as a multiple of ATR.

## Further reading

- Cont, R. (2001). "Empirical properties of asset returns: stylized facts and statistical issues." *Quantitative Finance*, 1(2), 223–236. [DOI 10.1080/713665670](https://doi.org/10.1080/713665670)
- Harvey, C. R., Hoyle, E., Korgaonkar, R., Rattray, S., Sargaison, M. and Van Hemert, O. (2018). "The Impact of Volatility Targeting." *The Journal of Portfolio Management*, 45(1), 14–33. [DOI 10.3905/jpm.2018.45.1.014](https://doi.org/10.3905/jpm.2018.45.1.014) · [author PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- Moreira, A. and Muir, T. (2017). "Volatility-Managed Portfolios." *The Journal of Finance*, 72(4), 1611–1644. [DOI 10.1111/jofi.12513](https://doi.org/10.1111/jofi.12513)
- Wilder, J. W. (1978). *New Concepts in Technical Trading Systems*. Trend Research.
