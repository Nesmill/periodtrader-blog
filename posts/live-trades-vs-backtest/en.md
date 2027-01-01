Say your bot won 55% of its trades in the backtest. You put it live, and it wins 3 of the first 10. It is tempting to switch it off. But in this hypothetical example, a bot that still works starts that badly, or worse, about one time in ten.

Period Trader v1.1.471 now draws a bot's real trades right after the backtest it came from, so this comparison is one you will see often.[1] Here is how to read it without fooling yourself, plus one thing to check today if you use trailing stops.

## What 3 wins out of 10 can tell you

Take two hypothetical bots. Each win and each loss is the same size, and trades do not affect each other. Costs are left out.

- **The bot still works:** it wins 55% of the time, as in the backtest. On average it makes 0.10 for every 1 it risks.
- **The edge is gone:** it now wins 45%. On average it loses 0.10 for every 1 it risks.

The first bot wins 3 or fewer of 10 trades 10.2% of the time. The second does it 26.6% of the time. A bad start makes the second bot more likely than it was, but both produce it often enough that ten trades cannot settle the question.

More trades help, though slowly. The middle column shows where a working bot lands at least 95% of the time. The last one shows how often the bot with no edge lands in that same range and looks fine.

| Closed trades | Wins you would expect from the working bot | The bot without an edge looks the same |
|---|---|---|
| 10 | 2 to 8 | 97% of the time |
| 20 | 7 to 15 | 87% |
| 50 | 21 to 34 | 71% |
| 100 | 45 to 65 | 54% |
| 200 | 96 to 124 | 22% |
| 400 | 200 to 239 | 2% |

These are exact binomial probabilities, and real trades are messier: wins and losses differ in size, and losses tend to cluster. We worked through a different payoff in [how many trades you need before you trust a backtest](/blog/how-many-trades-backtest).

> Ten trades can tell you that something is wrong with your orders. They can rarely tell you that something is wrong with your strategy.

## Expect live to be worse than the backtest

There is a second trap. You did not pick a random backtest. You picked one of the best, and part of what made it the best was luck.

A 2016 study compared 888 strategies built on the Quantopian platform with at least six months of later data that their authors had not seen. The backtest's Sharpe ratio, a common measure of return against risk, said almost nothing about what came next (R² below 0.025, where 1 would be a perfect prediction). And the more a strategy had been backtested, the bigger the gap.[2] Those later results were also simulated, so real orders could add costs on top.[3]

So a live result a little below the backtest is the normal case. The useful question is whether it is still good enough to cover your costs and your risk.

## How to read the new chart

You will find it in the **Research performance** panel, in the bot's **Details** and on the backtest's own page, once a bot has gone live with that backtest. Both halves share one picture, but their figures are never added together.[1][4]

- **Backtest, on the left:** the same simulated curve as before.
- **Not tested:** if more than a day passed between the end of the backtest and the launch, that stretch is marked. Nobody knows what the bot would have done there.
- **Went live:** from this line on, each step is a real trade that closed, in another colour. Trades on a demo account are labelled Demo.
- **Open trade:** shown with a dashed line as not closed. It is not in the live figures yet.

Below the chart, each side has its own row: growth, worst drop, win rate, number of trades and period. With fewer than 20 closed trades, the app adds a note that it is too early to compare.[4] The table above shows why you should not treat trade 20 as the finish line either.

### Three ways the picture can mislead you

1. **The two sides use different time scales.** The live part always takes up around a third of the width or more, even if it covers one week against a year of backtest. A steep live line may only be a stretched one. Compare the figures, not the slopes.
2. **A losing open trade is easy to miss.** Hypothetical example: you start with $1,000 and close three trades for +$18. The live row says +1.80%. If a fourth trade is open and down $25, you are really at −0.70%. Look at both.
3. **Percent is measured from the capital at launch.** A deposit you make later does not change that base. If the app has no record of the starting capital, it says so and gives no percent for those trades.[4]

A bot's live results also stay when you deploy it again. Before, a new deployment cleared them from view.[1]

## Before you switch the bot off

Work through these in order:

1. **Count closed trades.** Under 20, look for faults, not for a verdict.
2. **Compare the same days.** Test the strategy again on data that includes the live period. If the new test also lost on those days, the market was hard for this strategy. If it won while you lost, look at your fills, spread, fees and missed trades.
3. **Compare the size of wins and losses,** not only the win rate. A bot can win less often and still be fine if its winners are bigger.
4. **Use a loss limit you set beforehand.** You do not need proof that a bot is broken to stop it. If it reaches the most you agreed to lose, stop it, even at trade 12. We compared stop rules in [is your strategy broken or just in a drawdown](/blog/strategy-broken-or-drawdown).

## Check your trailing stops today

If you set a trailing stop yourself before v1.1.472, open the trade and make sure it is still on. When an exchange was disconnected for a moment, for example while the app was starting or while you replaced a key, the app could remove the trailing stop. The trade and its last stop loss stayed in place, but the stop no longer followed the price.[5]

Now it waits and continues when the exchange is back. Two limits remain: your own trailing stop only moves while Period Trader is open, and it ends if the trade's entry price changed during the disconnection, for example because you added to it.[4]

## Other changes since December 25

- **Closing again after no answer:** if an exchange does not answer a close, the app reads your account again. If the trade is still open, you can retry after about 10 seconds. It used to make you wait 15 minutes.[1]
- **Moved stops stay put:** on PeriodTrader Exchange and other accounts that are not your default, a stop or target you moved no longer jumps back on the chart.[6]
- **The $10 minimum notice has moved:** our December 25 post told you to look for it on the bot's card. It now appears once, when you start a new research bot for PeriodTrader Exchange. Live trials still trade that minimum when their risk asks for less, so [the arithmetic](/blog/minimum-order-real-risk) still applies.[7]
- **Partner brokers:** Exness, ThinkMarkets, Eightcap, Dominion Markets and Axi are now listed in the MetaTrader 5 panel. A connected account there can activate extra research bots on the Free plan and, for live accounts, monthly AI credits. We may earn a commission if you open an account through those links, so compare costs and regulation yourself.[8][9]
- **MetaTrader 5 login:** it is now confirmed by itself. Settings also lists the web browsers connected to your PC, with one switch to turn phone and web access off.[9]
- **Connections:** an exchange you connect or disconnect updates the top bar at once, and bot messages name PeriodTrader Exchange correctly.[10][11]
- **Long research histories:** research pages no longer freeze, and the app opens again on computers where it could stop at startup.[8][12]

## Sources

- [1] [Period Trader v1.1.471](https://github.com/Nesmill/period-trader/releases/tag/v1.1.471)
- [2] Wiecki, Campbell, Lent and Stauth (2016), [abstract at Quantpedia](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/)
- [3] [CXO Advisory's summary of the same study](https://www.cxoadvisory.com/big-ideas/in-sample-vs-out-of-sample-performance-of-888-trading-strategies/)
- [4] Chart rules, notes and limits read directly in the app, version 1.1.472.
- [5] [Period Trader v1.1.472](https://github.com/Nesmill/period-trader/releases/tag/v1.1.472)
- [6] [Period Trader v1.1.468](https://github.com/Nesmill/period-trader/releases/tag/v1.1.468)
- [7] [Period Trader v1.1.463](https://github.com/Nesmill/period-trader/releases/tag/v1.1.463)
- [8] [Period Trader v1.1.466](https://github.com/Nesmill/period-trader/releases/tag/v1.1.466)
- [9] [Period Trader v1.1.467](https://github.com/Nesmill/period-trader/releases/tag/v1.1.467)
- [10] [Period Trader v1.1.469](https://github.com/Nesmill/period-trader/releases/tag/v1.1.469)
- [11] [Period Trader v1.1.470](https://github.com/Nesmill/period-trader/releases/tag/v1.1.470)
- [12] [Period Trader v1.1.464](https://github.com/Nesmill/period-trader/releases/tag/v1.1.464)
