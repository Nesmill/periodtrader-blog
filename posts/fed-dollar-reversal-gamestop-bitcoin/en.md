Why did the dollar give back its entire rally after the Federal Reserve raised rates by 25 basis points? The answer depends in part on when you stopped watching. During the week of December 7–13, 2026, the timing of a bitcoin disclosure and a US inflation report mattered just as much for anyone trying to reconstruct what a strategy could have known.

## The dollar jumped. Then came the press conference

At 2 p.m. New York time on Wednesday, December 9, the Fed announced a new target range of 4% to 4.25% for the federal funds rate. The US Dollar Index (DXY) jumped and US stocks fell. By the end of the afternoon, the dollar had surrendered the gain and the S&P 500 had recovered from its initial drop.

Between those snapshots came the press conference, starting at 2:30 p.m. BabyPips tracked the reversal as Fed Chair Kevin Warsh spoke. Reuters reported that the dollar lost its earlier gains. The timing tells us when the move faded. It cannot tell us which sentence, if any, made traders change their minds.

One possible explanation is that the rate increase itself was widely expected. Once the decision was public, attention could shift to how much further rates might rise. A strategy that simply assigns a positive sign to the dollar on every rate hike leaves out what the market expected before the announcement.

Consider a hypothetical breakout rule that triggers as soon as the index clears its preannouncement high. Another version requires it to finish the session above that level. If the index crosses the high and then falls back below it, only the first rule fires. A daily close alone cannot tell you whether that first entry was possible at your broker’s quoted spread.

## GameStop’s December news was an earlier bitcoin sale

On December 8, GameStop disclosed that it had sold about 3,858 bitcoin for US$328.7 million during the quarter ended October 31. The Block reported the sale that evening. GameStop’s quarterly filing also lists bitcoin delivered to settle options. Those transfers were noncash transactions, separate from the sale.

Imagine a chart with a single arrow labeled “GameStop sells bitcoin” on December 8. A reader could reasonably think thousands of coins hit the market that Tuesday. The filing puts the sales in an earlier quarter and gives an aggregate amount. It does not provide a timestamp for each fill.

Moving the arrow back to October 31 creates a different problem. A backtest that reads December’s filing on the last day of October has access to information from the future. For a strategy built around disclosures, the relevant question is when the document became available to the system. For a study of actual selling pressure, the execution records would matter instead. The filing alone cannot answer both questions.

## November inflation arrived on Thursday

At 8:30 a.m. New York time on December 10, the Bureau of Labor Statistics reported that US consumer prices fell 0.1% in November after rising 0.4% in October, on a seasonally adjusted basis. Energy fell 4.6%. Excluding food and energy, the index rose 0.2%.

That split matters for a rule described loosely as “inflation fell.” A test based on a negative monthly reading would pass for the overall index and fail for the core measure. Both figures describe the same month. Neither published figure was available to a public news feed at the time of Wednesday’s Fed announcement.

A forecast made before the vote is a legitimate input if you kept a dated copy. Replacing it later with the actual release changes the test. Even a forecast that turned out exactly right needs its own timestamp.

## A note that makes the trade reproducible

In Period Trader, under **Trade Journal → Notes → New note**, a useful title for Wednesday’s review would be “DXY: first break or closing confirmation?” In the text, record the release time, the first quote your system received and the moment the rule could act. Mark a missing quote as unknown rather than substituting the candle high.

Now cover the rest of the chart. Could someone reading that note reproduce the decision without seeing the reversal, Thursday’s inflation data or a later filing? That is the test worth keeping from this week.

## Sources

- [Federal Reserve · FOMC](https://www.federalreserve.gov/monetarypolicy/files/monetary20261209a1.pdf)
- [Reuters · StreetInsider](https://www.streetinsider.com/Reuters/Trading%2BDay%3A%2BFed%2Bfires%2Bup%2Bthe%2Bengines/27457877.html)
- [BabyPips · DXY / S&P 500](https://www.babypips.com/news/daily-financial-forex-market-recap-2026-12-09)
- [GameStop · SEC 10-Q](https://www.sec.gov/Archives/edgar/data/1326380/000132638026000075/gme-20261031.htm)
- [The Block · GameStop](https://www.theblock.co/news/business/2026-12-08-gamestop-exits-bitcoin-treasury-452545)
- [BLS · CPI-U](https://www.bls.gov/news.release/archives/cpi_12102026.htm)
- [CBS News](https://www.cbsnews.com/news/cpi-report-inflation-november-2026/?ftag=YHF4eb9d17)
