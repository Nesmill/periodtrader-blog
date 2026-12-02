Some backtests are not unlucky or overfit. They are simply wrong: somewhere in the code or the data, the strategy gets to see something it could not have known at the time, or the losers have quietly been removed from the test. The result looks like an edge, and it disappears the day the strategy trades live.

This post covers the two most common culprits, look-ahead bias and survivorship bias, with two hypothetical simulations that show how large the effect can be, and a checklist to catch both. All numbers come from simulations, not from real trading, except where a source is cited.

## Look-ahead bias: trading on information from the future

Look-ahead bias happens when a backtest uses data that would not have been available at the moment of the decision. In live trading it cannot happen, because the future does not exist yet. In a backtest every bar is already on disk, so one wrong index is enough to let the future leak in.

The usual suspects are small:

- **Same-bar fills.** The signal is calculated on a bar's close, but the trade is filled at that same bar's open, a price that came hours or minutes before the signal existed.
- **Unfinished higher-timeframe bars.** An hourly strategy filters trades with "today's daily close", which is only known at the end of the day.
- **Indicators that use later bars.** Pivots, fractals and zigzags are only confirmed a few bars later. If the backtest places them on the bar where they appear on the chart, it knows the turning point in advance.
- **Revised or adjusted data.** Prices and data that were corrected after the fact are not what a trader saw at the time.

TradingView's Pine Script manual calls the visible version of this problem repainting, which it defines as "script behavior causing historical vs realtime calculations or plots to behave differently". It estimates that "more than 95% of indicators in existence exhibit some form of repainting behavior", most of it harmless, but it labels scripts that "leak future information into the past" as unacceptable. Its example is a higher-timeframe request with look-ahead switched on, which "will return data from the future on historical bars, which is dangerously misleading", while in real time "no lookahead is possible".

### A hypothetical simulation: one bar of cheating

> **Hypothetical simulation.** 200 random price paths of 18,000 hourly bars each, built as a random walk with zero drift, so no strategy can have a real edge. The rule: go long when the close crosses above its 20-bar average, exit at the close five bars later. No costs. We tested three versions of the same rule.

| Version | Trades | Win rate | Average per trade | Profit factor | 100-trade backtests in profit |
|---|---|---|---|---|---|
| Correct: signal at the close, entry at the next bar's open | 171,942 | 49.9% | 0.00% | 1.00 | 49.9% |
| Leak 1: entry at the open of the signal bar | 171,864 | 70.1% | +0.25% | 3.80 | 100% |
| Leak 2: correct entry, but filtered with the same day's daily close | 95,624 | 66.0% | +0.17% | 2.86 | 100% |

The correct version does exactly what it should on random data: about half its trades win and the profit factor is 1.00. Moving the entry back by a single bar turns the same rule into something that wins 70% of the time with a profit factor of 3.80. Every one of the 100-trade backtests built from it ended in profit.

The leaks also look realistic. Neither version won every trade, and over its first 500 trades leak 1 still had a 3.1% drawdown and leak 2 a 1.5% drawdown. Nothing about the equity curve says "impossible". That is what makes look-ahead dangerous: a small leak produces a result that looks like a very good strategy, not like a bug.

## Survivorship bias: testing only the winners

Survivorship bias happens when the test uses only the markets that still exist today. Stocks that went bankrupt or were delisted, funds that closed and coins that were removed from an exchange are missing from today's list, and they usually disappeared because they did badly.

The research on this is old and consistent. Elton, Gruber and Blake tracked every mutual fund that existed at the end of 1976 and note that "funds that disappear tend to do so due to poor performance". Shumway found a related problem in the CRSP stock database used by academics: most stocks delisted for poor performance had no delisting return at all, and the omitted returns "average about -30 percent". He suggested testing strategies with −30% in place of the missing returns, with −100% as an upper bound.

### A hypothetical simulation: a universe with no edge

> **Hypothetical simulation.** 1,000 stocks over 10 years of monthly returns. Each stock has an expected monthly return of exactly zero and 12% monthly volatility. A stock is delisted the first month its price falls below 10% of where it started, and that month's return is replaced by −30% or −100%, the two values Shumway suggests. We repeated the whole experiment for 200 universes. The strategy: each month, buy the 10% of stocks that fell the most last month, hold for one month.

| Delisting return | Stocks delisted in 10 years | Buy and hold, all stocks, per year | Buy and hold, survivors only, per year | Strategy, all stocks, per year | Strategy, survivors only, per year |
|---|---|---|---|---|---|
| −30% | 20.0% | −0.14% | +1.97% | −0.86% | +5.66% |
| −100% | 19.6% | −0.14% | +2.04% | −4.18% | +5.67% |

The figures are medians across the 200 universes. A backtest run on the survivors, which is what you get if you download today's list of stocks and test the last ten years, shows a "buy the losers" strategy earning about 5.7% a year. On the full universe the same strategy loses money. In all 200 universes the survivors-only backtest beat the full one.

The reason is simple: buying last month's biggest losers is a bet that they will recover. In the survivors-only data, every stock is one that did recover, at least enough to stay listed. The ones that kept falling were removed before the backtest started.

The same logic applies outside stocks. A crypto backtest built from the coins an exchange lists today leaves out every coin it has since delisted. A strategy that rotates into "the strongest funds" or "the top 20 coins" needs the list as it was on each date, not as it is now.

## How to catch both before they cost money

Neither bias shows up in the equity curve. You have to check the method:

- **Write down when each value becomes known.** For every input, note the exact moment it exists. A signal from a bar's close can only trade on the next bar.
- **Re-run with the entry one bar later.** If the results collapse, the strategy was living on the timing of its fills, which is a warning sign even when there is no outright leak.
- **Compare the backtest with real-time signals.** Run the strategy forward on live data without orders, then rerun the backtest over the same days. The trades should match. If the backtest shows signals that never appeared in real time, something repaints.
- **Use confirmed higher-timeframe values only.** On an hourly chart, the daily trend should come from yesterday's daily bar, not today's.
- **Check where your market list comes from.** For stocks, use a database that includes delisted names and their delisting returns. For crypto and funds, use the list as it was on each date.
- **Be suspicious of returns that are too smooth.** Very high win rates, very small drawdowns or very high profit factors are more often a bug than an edge.

Some of these checks can be automated, but only for the obvious cases. In Period Trader, **Settings → Deployment** has a **Not adjustable** section of fixed rules for backtests that are artifacts rather than merely weak: a return above 500% is rejected as a look-ahead artifact, a profit factor in the hundreds over 100 or more trades and zero drawdown over 100 or more trades are rejected, and walk-forward validation must pass. Note what that means for the simulation above: leak 1, with its profit factor of 3.80 and real drawdowns, would not trip any of those limits. Rules like these catch impossible results; subtle leaks still need the checks in the list.

> A backtest can only be as honest as its data and its clock. If the strategy could not have known it at the time, or could not have traded it at the time, it does not belong in the test.

## Further reading

- TradingView, Pine Script User Manual, [Repainting](https://www.tradingview.com/pine-script-docs/concepts/repainting/).
- Shumway (1997), [The Delisting Bias in CRSP Data](https://doi.org/10.1111/j.1540-6261.1997.tb03818.x), *The Journal of Finance* 52(1). An author copy is on [tylergshumway.org](https://www.tylergshumway.org/Shumway-DelistingBiasCRSP-1997.pdf).
- Elton, Gruber and Blake (1996), [Survivorship Bias and Mutual Fund Performance](https://doi.org/10.1093/rfs/9.4.1097), *The Review of Financial Studies* 9(4).
