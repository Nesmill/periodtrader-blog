Did Nvidia lose 90% of its value over a weekend in June 2024? The quoted price went from $1,208.88 at Friday's close to $121.79 at Monday's.[1][2] The stock had actually gained 0.7%. In between, each share became ten.[3] A trader reading the news knows that. A backtest fed raw prices doesn't, and it will book a crash that nobody lived through.

## The price changed, the position didn't

A split changes the number of shares and the price per share in opposite directions. FINRA's investor guide puts it simply: the total value of your shares is the same as before.[4] A reverse split does the same thing the other way around, with fewer shares at a higher price.

On an unadjusted chart, that bookkeeping looks like a return. These are the moves each ratio would print if the market itself didn't move at all.

| Split | Price multiplied by | False return in raw data |
| --- | --- | --- |
| 2-for-1 | 0.5 | −50.0% |
| 4-for-1 | 0.25 | −75.0% |
| 10-for-1 | 0.1 | −90.0% |
| 1-for-5 reverse | 5 | +400.0% |
| 1-for-12 reverse | 12 | +1,100.0% |

The reverse rows deserve the most suspicion. A false crash makes a long strategy look broken, so you go looking for the bug. A false gain makes it look brilliant, and few people audit their best trade.

## What it does to a backtest

Take a hypothetical long position: 100 shares at $1,000, with a price that stays flat through a 10-for-1 split. The real holder ends up with 1,000 shares at $100 and no profit or loss. A simulator that still holds 100 shares records a loss of $90,000. The opposite case is a hypothetical $1,500 position, 10,000 shares at $0.15. After a flat 1-for-12 reverse split, that same simulator shows a gain of $16,500.

The damage goes past one trade, because indicators remember old prices:

- **Moving averages.** In the flat example, the 50-session simple average is still $982 on the first day at $100. Price stays below it for 49 sessions, a downtrend made entirely of old bars.
- **ATR.** Suppose the stock's true range was a steady $20 before the split and $2 after it. The gap alone can push a 14-session simple ATR from $20 to about $83 on split day. A stop set at two ATRs would then sit about $166 away from a $100 stock.
- **Stops.** On a long position, a stop left at the old scale triggers on the first bar after a forward split.

One bad bar can therefore produce a false loss, a run of false signals and wrong position sizes for weeks.

## Adjusted prices fix returns and hide something else

The usual cure is back-adjustment: multiply every price before the split by the split ratio. Yahoo's documentation uses 0.5 for a 2-for-1 split and 5 for a 1-for-5 reverse split.[5] The false jump disappears, and percentage returns make sense again.

The catch is that old prices are no longer the prices people traded. Boxlight, a Nasdaq-listed company, shows how far that can go. It completed four reverse splits between June 2023 and June 2026: 1-for-8, 1-for-5, 1-for-6 and 1-for-6.[6][7][8][9] Multiply those and you get 1,440. Yahoo's split-adjusted close for December 31, 2021 is $1,987.20.[10] Divide by 1,440 and you recover what the stock actually closed at: $1.38.

A fifth one, 1-for-12, is scheduled to take effect on December 29, 2026.[11] Once data vendors apply it, that same 2021 close should read about $23,846. Nothing about 2021 will have changed.

Now imagine a rule that says "only trade stocks above $5". On adjusted data, it accepts a stock that was trading at $1.38. It passes because of splits that hadn't happened yet, which is a form of [look-ahead bias](https://periodtrader.com/blog/lookahead-survivorship-bias). The same problem touches anything measured in dollars or shares: minimum price filters, round-number levels, per-share commissions and position size. A hypothetical $10,000 buys 8 whole Nvidia shares at $1,208.88 but 82 at the adjusted $120.89, so a per-share commission would be charged on about ten times too many shares.

A workable rule is to use split-adjusted prices for returns and indicators, and the original prices for anything that depends on what a share cost that day.

## Dividends are a separate switch

"Adjusted" doesn't mean the same thing everywhere. Yahoo's close column is adjusted for splits, while its adjusted close also accounts for dividends.[5][12] TradingView recalculates historical prices after a split, but dividend adjustment is a chart setting you turn on.[13][14]

Either choice can be reasonable. Mixing them is not. If your entries use the open and your exits use a dividend-adjusted close, part of the result comes from comparing two different scales. Pick one basis for all four prices in the bar and write it down next to the result.

## Check your data in five steps

1. **List the big overnight moves.** Flag every close-to-open change beyond, say, 40% in either direction.
2. **Compare the ratio.** Divide the new price by the old one. Nvidia's closes give 0.1007, almost exactly one tenth. Results near 0.5, 0.25, 5 or 12 are suspects too.
3. **Confirm it at the source.** Look for the company's announcement or filing. A real collapse can also land near a round ratio, so don't correct a bar on the number alone.
4. **Check the volume.** Share volume needs the inverse adjustment. If only the price was fixed, volume filters will still jump on split day.
5. **Rerun without the affected trades.** If the result depends on one of them, you have a data question to settle before you have a strategy.

In Period Trader, open a backtest's details and choose **View on chart** to see its recorded trades. If you're testing a stock, start with the largest winner and the largest loser, and compare their dates with the company's split history.

## Live orders need the same care

Stored price levels go stale too. FINRA's rule for member firms says a pending order in a stock going through a reverse split must be cancelled. For forward splits, it adjusts some open orders and exempts others, including open sell orders, and orders governed by exchange rules are outside that part.[15] Your broker's handling may differ, so ask before the date arrives. If a bot keeps its own stop or target in a file, that number won't adjust itself.

Before you trust a stock backtest, find its biggest overnight jump. Either the market moved, or someone changed the size of the unit.

## Sources

- [1] [Yahoo Finance: Nvidia after its 10-for-1 split](https://ca.finance.yahoo.com/nvidia-stock-rises-after-10-for-1-stock-split-204412528.html)
- [2] [Yahoo Finance: NVDA price history](https://finance.yahoo.com/quote/NVDA/history/)
- [3] [Nvidia: split announcement, May 2024](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2025)
- [4] [FINRA: A guide to stock splits](https://www.finra.org/investors/insights/piece-by-piece-guide-stock-splits)
- [5] [Yahoo Help: What is the adjusted close?](https://help.yahoo.com/kb/SLN28256.html)
- Boxlight filings at the SEC: [6] [June 2023](https://www.sec.gov/Archives/edgar/data/1624512/000110465923070796/tm2318483d1_ex99-1.htm), [7] [February 2025](https://www.sec.gov/Archives/edgar/data/1624512/000162828025005314/boxl-reversestocksplitexx9.htm), [8] [December 2025](https://www.sec.gov/Archives/edgar/data/1624512/000162828025058104/boxl-reversestocksplitexx9.htm), [9] [June 2026](https://www.sec.gov/Archives/edgar/data/0001624512/000121390026070452/ea029502501ex99-1.htm), [11] [December 2026](https://www.sec.gov/Archives/edgar/data/0001624512/000143774926040619/ex_1060305.htm)
- [10] [Yahoo Finance: BOXL price history](https://finance.yahoo.com/quote/BOXL/history/), read December 23, 2026
- [12] [Ian D. Gow: Stock returns on Yahoo Finance](https://iangow.github.io/notes/published/yahoo-returns.html)
- TradingView: [13] [stock splits](https://www.tradingview.com/support/solutions/43000765406/), [14] [dividend adjustment](https://www.tradingview.com/support/solutions/43000590597-how-to-adjust-data-for-dividends/)
- [15] [FINRA Rule 5330: Adjustment of Orders](https://www.finra.org/rules-guidance/rulebooks/finra-rules/5330)
