On December 10, 2026, US inflation came out and the EUR/USD spread went from 0.5 to 3.4 pips. That is the moment traders are warned about. But the widest spread of that day came almost nine hours later, with no release on the screen: 5.5 pips, at 5:15 p.m. in New York.

We measured both moments, and several more, in the public tick archive of one broker, Exness.[1] Your broker's numbers will differ. The pattern is worth checking on your own account, because a wide spread can close a trade at a price your chart never shows.

## Two prices, one chart

Every pair has two prices. You buy at the ask and sell at the bid, and the spread is the distance between them. On one standard lot of EUR/USD, a pip is worth $10, so 0.5 pips costs $5 and 5.5 pips costs $55.

MetaTrader 5 builds its candles from the bid.[2] The ask isn't there unless you turn it on. That matters for stops:

- **A long position** closes by selling, so its stop is checked against the bid, the price you see.
- **A short position** closes by buying, so its stop is checked against the ask, the price you don't see.[3]

When the spread widens, the ask can rise while the candle barely moves.

## What the spread did at six US releases

All times are New York time. "Normal" is the median spread in the hour before the release. "Peak" is the widest quote within ten minutes on either side of it. "Time wide" adds up the seconds the spread spent above one and a half times normal in that window.

| Date and release | Normal | Peak | Time wide | Widest, 4 to 6 p.m. |
| --- | --- | --- | --- | --- |
| Nov 6, jobs | 0.6 | 1.4 | 164 s | 1.4 |
| Nov 10, inflation | 0.6 | 3.4 | 163 s | 5.7 |
| Nov 18, Fed minutes | 0.6 | 0.6 | 0 s | 3.2 |
| Dec 4, jobs | 0.5 | 1.4 | 138 s | 3.4 |
| Dec 9, Fed decision | 0.5 | 1.4 | 152 s | 6.9 |
| Dec 10, inflation | 0.5 | 3.4 | 108 s | 5.5 |

*EUR/USD spread in pips, Exness tick archive. November 6 and December 4 were Fridays, when the market closes for the weekend at 5 p.m.*

Three things stand out.

**It starts before the number.** In the five releases that moved the spread, it had already gone to 1.4 pips about a minute and a half early. The 3.4-pip peak on both inflation days lasted less than a second.

**Not every release does it.** November's Fed minutes left the spread untouched. The minutes of the December meeting are due today, December 30, at 2 p.m.[4] One quiet release says nothing certain about the next one.

**The end of the New York day was worse.** We checked 34 sessions, Monday to Thursday, from November 2 to December 29. In all 34, the widest EUR/USD spread between midnight and 6 p.m. came after 4 p.m. In 32 of them it came between 5 and 6 p.m.

USD/JPY was more extreme. On December 10 its spread peaked at 1.2 pips on the inflation data and at 34.9 pips at 5:21 p.m.

An FXStreet analysis published on December 28 found the same hour. It used the same broker's history over 65 evenings and got a median of 2.6 pips on EUR/USD from 5 to 6 p.m., against 0.6 in the New York morning. A second price source also showed a wider spread in that hour.[5]

## Why it opens

Someone has to quote both prices, and that someone can lose money when the price is about to jump. A classic study of US Treasuries, by Michael Fleming and Eli Remolona, found that the spread "widens dramatically at announcement", and linked it to dealers' concern about the inventory they hold.[6] A BIS report on currency markets describes the same defense: dealers widen their prices when volatility raises their risk.[7]

The late-day case is about timing. Five in the afternoon in New York is the daily rollover, when one currency trading day ends and the next one begins. We can measure the wider spread in that hour. Our data can't prove its cause.

## The stop your chart never touched

Here is a hypothetical trade placed on real quotes from November 10. We chose the stop level to show the effect.

1. Just before the inflation data, you sell EUR/USD at 1.12120, with a stop at 1.12240. That's 12 pips of risk, sized to lose $100.
2. A second and a half after 8:30, the bid reaches 1.12225. That is the high your candle will show, 1.5 pips below your stop.
3. At that same instant the spread is 3.4 pips, so the ask is 1.12259. Your stop triggers.
4. Filled at that ask, you lose 13.9 pips, about $116.
5. Within the same minute, the ask falls to 1.11800, which is 32 pips in your favor.

With the normal 0.6-pip spread, the ask would have been 1.12231 and the stop would have survived.

> The chart says the price never got there. The chart is showing you the other price.

## The spread wasn't the biggest problem

On December 10, one quote had the ask at 1.08628. The next one, 0.12 seconds later, had it at 1.08804. That's a jump of 17.6 pips, of which only 2 came from the wider spread. The rest was the price itself moving.

A hypothetical short with its stop at 1.08640 had no quote to close at near that level. The first one available was 16.4 pips worse. A tighter spread would hardly have helped. We covered that problem in [what a price gap does to a stop](/blog/stop-loss-holiday-gap).

So the two moments carry different risks. At a release, the bigger danger is the jump. Late in the New York day, the spread alone can do the damage.

## What this does to a backtest

Most backtests charge one spread on every trade. In our December data, weighted by time from Monday to Friday, the EUR/USD average was 0.61 pips, and the spread was above 1 pip only 4.4% of the time. As an average, 0.61 is right. For a strategy that trades after 5 p.m., it's far off.

| Stop distance | Cost at the 0.61 average | Cost at 3.0, the 5 to 6 p.m. median |
| --- | --- | --- |
| 5 pips | 0.12R | 0.60R |
| 10 pips | 0.06R | 0.30R |
| 30 pips | 0.02R | 0.10R |

*Hypothetical cost of one full spread per trade, where R is the amount risked. The 3.0 median covers Monday to Thursday, December 1 to 29.*

A strategy that earns 0.15R per trade before costs would survive the first column with a 10-pip stop and lose money in the second. Our post on [trading costs](/blog/trading-costs-spread-commission-slippage) shows how to work with R.

Period Trader has this limit too. When MetaTrader 5 can supply the quotes, its backtests charge an average spread from your account's last 72 hours. That beats a single snapshot, but it is still one number for every hour of the day.

## Five checks for your own trades

1. **Turn on the Ask line.** In MetaTrader 5 it's in the chart's properties, under "Show Ask price line".
2. **Leave room above a short's stop.** Add the widest spread you expect to the distance, then reduce the position so the dollar risk stays the same.
3. **Look at the clock.** Find out what time it is where you are when New York reaches 5 p.m. In the Dominican Republic it's 6 p.m. in winter and 5 p.m. in summer.
4. **Look at the calendar.** The next US jobs report is on January 8 and the next inflation report on January 13, both at 8:30 a.m.[8] In Period Trader's chart, the **News** button opens the economic calendar.
5. **Split your backtest by hour.** If the profit comes from trades opened or closed between 5 and 6 p.m., run it again with the spread of that hour.

To measure your own broker, open Symbols in MetaTrader 5, request the ticks for one pair and export them.[9] Subtract the bid from the ask and look at the maximum for each hour. That table will tell you more about your stops than the spread on the broker's website.

## Sources

- [1] [Exness: public tick archive](https://ticks.ex2archive.com/), EUR/USD and USD/JPY, November 2 to December 29, 2026; our calculations
- MetaTrader 5 help: [2] [chart settings](https://www.metatrader5.com/en/terminal/help/charts_advanced/charts_settings), [3] [how stops are checked](https://www.metatrader5.com/en/terminal/help/trading/general_concept), [9] [tick history](https://www.metatrader5.com/en/terminal/help/trading/market_watch)
- [4] [Federal Reserve: December 2026 calendar](https://www.federalreserve.gov/newsevents/2026-december.htm)
- [5] [FXStreet: spreads at 5 p.m. ET](https://www.fxstreet.com/analysis/eur-usd-and-usd-jpy-spreads-are-about-four-times-wider-at-5-pm-et-year-end-is-usually-no-worse-202612281253)
- [6] [Fleming and Remolona, Journal of Finance, 1999](https://doi.org/10.1111/0022-1082.00172)
- [7] [BIS Papers No 90: foreign exchange liquidity in the Americas](https://www.bis.org/publications/paper-90-foreign-exchange-liquidity-americas.pdf)
- [8] US Bureau of Labor Statistics: [jobs report dates](https://www.bls.gov/schedule/news_release/empsit.htm), [inflation dates](https://www.bls.gov/schedule/news_release/cpi.htm)
