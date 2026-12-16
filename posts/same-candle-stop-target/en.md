The same candle can give a hypothetical trade +2R or −1R without changing a single price on the chart. When the stop and profit target both sit inside the candle's range, the result depends on which level price reached first. The candle doesn't tell you that.

## One candle, two possible trades

Suppose a hypothetical long position is already open from 100 when the candle begins. Its stop is at 98 and its profit target is at 104. Both exits are active before the candle opens, and the first exit closes the entire position and cancels the other order. For this example only, assume price moves through each level without gaps, orders fill at their stated prices, and there are no fees or slippage.

The candle opens at 100, reaches a high of 105 and a low of 97, and closes at 101. Those four values are its open, high, low and close, or OHLC. Here are two paths consistent with that exact same candle. The arrows are possible routes, not observed trades.

| Hypothetical path | First exit | Hypothetical result |
| --- | --- | --- |
| 100 → 105 → 97 → 101 | Target at 104 | +2R |
| 100 → 97 → 105 → 101 | Stop at 98 | −1R |

Here, 1R is the two-point distance from entry to stop. The target is four points above entry, so the target-first path earns +2R in this illustration. The other path exits two points below entry, or −1R. The high and low tell you both levels were crossed on these paths; the close above entry tells you nothing about which exit happened first.

## Find the rule your simulator used

A platform that reports a single exit for that candle has to get the order of events from something other than just those four prices. In its default historical simulation, TradingView's broker emulator uses the open's proximity to the high and low to pick an assumed path.[1] NinjaTrader's Standard historical fill resolution likewise uses that proximity to build three virtual segments of the bar.[2] Those are documented simulation rules, not observations of what happened in the market.

Look up the fill rule for the engine and settings that produced your report. An exit marker tells you what the simulator recorded, not which trades the market would have filled. Also check when orders became active. The example starts with an open position; if the entry happened inside the candle, one of the extremes might have occurred before either exit could work. Don't use an earlier touch to credit a later order.

## Measure how much that assumption matters

Start with a list of trades for which both exits were already active and the price range reaches both. Keep those cases separate from resolved trades. Compare two scenarios on that list: target first on each ambiguous trade, then stop first on each. Hold the rest of the trade ledger fixed for this first comparison.

Take a hypothetical ledger with four ambiguous trades like the one above and −6R from all the other trades combined. The target-first scenario gives −6R plus four lots of +2R, for +2R overall. The stop-first scenario gives −6R plus four lots of −1R, for −10R. That's a 12R difference and a change of sign from the same fixed ledger, with no change to the entry signal. Neither scenario estimates how often a target or stop was reached first. This is a sensitivity check, not a forecast or a bound on live losses.

If exits affect re-entry, position size or whether the next signal is allowed, changing an exit can change later trades. For those strategies, a second step is to rerun the full test under each supported execution rule instead of assuming the fixed ledger will hold.

## Check the sequence without changing the signal

When finer data is available, use it for execution while leaving the signal on its original timeframe. TradingView documents the use of lower-timeframe bars for higher historical detail when those bars are available; NinjaTrader describes using a finer secondary series for historical fills.[1][2] If the stop and target fall in different smaller bars and both orders were already active, those bars can establish which level came first in the recorded price series. If both levels are still inside one smaller bar, the same ambiguity remains. More detail about price order is not proof that your particular order would have filled.

To find a trade worth checking in Period Trader, open a backtest's details and choose **View on chart** to see its recorded trades. Start with a candle that spans both exit levels. Note the two prices, when the orders became active and what the backtest reported. If you can't establish the sequence from finer data, label the trade unresolved and keep the two scenarios visible when you compare results. A clean-looking candle is not a record of the order in which prices traded.

## Sources

- [1] [TradingView: Pine Script Strategies](https://www.tradingview.com/pine-script-docs/concepts/strategies)
- [2] [NinjaTrader: Understanding Historical Fill Processing](https://static.ninjatrader.com/support/helpGuides/nt8/understanding_historical_fill_.htm)
