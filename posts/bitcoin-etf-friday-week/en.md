U.S. spot bitcoin ETFs took in $12.6 million on Friday, December 18, 2026. That was their first positive session of the week, but it left them with $902.4 million in net outflows from December 14 through 18.[1][2][11]
The yen and U.S. stocks offered different versions of the same lesson: the answer changes when you change what you measure.

## Bitcoin ETFs: A positive Friday was not a positive week

Farside Investors recorded four consecutive sessions of net outflows: $293.2 million on Monday, $250.8 million on Tuesday, $281.6 million on Wednesday and $89.4 million on Thursday.[1]
Friday's $12.6 million inflow reduced the week's net outflow, but it didn't erase it.[1][2]
The figures are in U.S. dollars and cover the funds in Farside's U.S. spot bitcoin ETF table.[1]
The weekly number here is the sum of those five reported sessions, not a rolling seven-day count.

Neither figure is bitcoin's return. The first measures net dollars flowing into or out of a set of funds on one trading day; the second adds up the same measure over the week. Trading volume in the ETF shares and the change in bitcoin's spot price are separate quantities. If your research uses ETF flows, keep the sign of the latest day and the sign of the weekly total in separate fields. Otherwise a headline about the day can look like confirmation of a weekly reversal that isn't in the data.

There is a timing issue too. In a backtest, save when the flow figure first became available to the strategy, not just the date on the row. A value labelled Friday isn't necessarily available for a Friday morning trade. If the historical record doesn't give you the publication time, you can't use that row alone to establish when the signal could have fired.

## Japan: The policy rate rose and the yen weakened

On December 18, the Bank of Japan set its target for the uncollateralized overnight call rate at around 1.50%, up from 1.25%, a 25-basis-point increase.[3][4]
The BOJ's own currency sheet shows USD/JPY quoted at 159.76–78 at 9 a.m. Tokyo time and 161.05–07 at 5 p.m. that day. Those are yen per dollar, so the higher quote means a weaker yen. Reuters separately reported the yen's decline after the decision.[4][5]

Those two snapshots describe the direction across a Tokyo session, not the size of the immediate move at the announcement. And the fact that the yen weakened doesn't, by itself, tell us how much of the hike traders had already priced in or which orders moved the market. For event research, give the rate decision and the price response their own fields. When testing the price response, anchor the window before and after the release, rather than assuming a morning-to-evening change measures only that one event.

## U.S. stocks: The index and a chip stock went opposite ways

The S&P 500 closed at 7,301.33 on December 18, up 1.46% from Thursday's 7,196.60 close.[6][7]
It finished 3.33% above the prior Friday's 7,066.17 close, even though Monday's close had been lower than that starting point.[6][7]
Micron went the other way on Friday: it fell about 6.2% in the U.S. session that followed the company's fiscal first-quarter report the previous evening.[8][9][10]

That split matters if an index is a filter for a strategy that trades individual stocks. Index direction and the direction of a stock on its own earnings day aren't interchangeable. An index-only backtest can't tell you what it cost to fill an order in that stock, or whether a gap cleared your intended entry. To study those questions, keep the stock's own session and execution data attached to each signal.

## Three checks before calling a reversal

- **Match the window.** Put the daily ETF flow next to the sum of the five fund sessions, not next to a weekend bitcoin candle.
- **Match the clocks.** Keep the BOJ decision separate from the Tokyo quote snapshots. For a rule that acts on the news, check when the information first became available.
- **Match the instrument.** Read the index close as an index result. Use the traded stock's data to evaluate the actual fill.

The week gives three useful comparisons, not a single explanation for all three markets. Keeping the baseline visible is what makes each comparison worth testing.

## Sources

[1] [Farside Investors: daily U.S. spot bitcoin ETF flows](https://farside.co.uk/BTC/)

[2] [The Crypto Times: five-session ETF flow recap](https://www.cryptotimes.io/2026/12/20/bitcoin-etfs-shed-902m-in-five-days-as-ether-funds-attract-new-money)

[3] [Bank of Japan: December 18 policy decision](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)

[4] [Reuters: BOJ decision and yen reaction](https://www.investing.com/news/economy-news/bank-of-japan-to-raise-rates-to-31year-high-signal-more-hikes-5093498)

[5] [Bank of Japan: December 18 Tokyo FX quotes](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261218.pdf)

[6] [FRED / S&P Dow Jones Indices: S&P 500 daily closes](https://fred.stlouisfed.org/data/SP500)

[7] [Associated Press: Friday close and weekly stock tally](https://apnews.com/article/wall-street-stocks-dow-nasdaq-d4b680a5fa081093dd08a4b022ae55ac)

[8] [Kiplinger: December 18 U.S. market close](https://www.kiplinger.com/investing/stocks/nasdaq-rises-again-while-micron-gets-mauled-stock-market-today)

[9] [Micron: fiscal Q1 2027 earnings release](https://micron.gcs-web.com/static-files/12ec606a-6d81-41f7-b27f-a13eb81699b4)

[10] [Stock Titan: December 18 closing stock recap](https://www.stocktitan.net/articles/stock-market-today-live-december-18-2026)

[11] [HokaNews / SoSoValue: weekly ETF flows](https://www.hokanews.com/2026/12/bitcoin-spot-etfs-face-902-million-in.html)
