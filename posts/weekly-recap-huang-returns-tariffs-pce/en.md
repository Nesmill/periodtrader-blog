Last week (November 23–27, 2026) stocks won back most of the previous week's losses. The S&P 500 gained 5.6%, its best week since April 2025, after Nvidia's board brought back Jensen Huang as CEO and the stock rose 31.5% in a single day. Wednesday brought new US tariff proposals and a hot inflation reading, yet the index closed only 0.3% lower after being down as much as 3.2%. Bitcoin, by contrast, barely moved as investors kept pulling money out of bitcoin funds.

Below: what changed, why systematic traders should care, and what is still open.

## The week in numbers

| Market | Close, Fri Nov 27 | Change vs. Fri Nov 20 |
|---|---|---|
| S&P 500 | 7,297.49 | +5.6% |
| Nasdaq Composite | 24,129.50 | +6.7% |
| Dow Jones Industrial Average | 50,774.94 | +5.5% |
| Cboe Volatility Index (VIX) | 23.81 | -34% |
| Nvidia (NVDA) | $150.49 | +19.9% |
| PHLX Semiconductor Index | 9,186.71 | +9.3% |
| US 2-year Treasury yield | 4.69% | +6 bp |
| US 10-year Treasury yield | 4.94% | +2 bp |
| US Dollar Index | 104.01 | +0.2% |
| USD/JPY | 159.28 | -0.3% |
| Gold futures | $3,639.60 | +3.5% |
| Brent crude, January futures | $95.44 | +3.1% |
| Bitcoin (USD) | $59,866 | +1.8% |
| Nikkei 225 (Japan) | 58,711.11 | +4.0% |

Data: AP (US indices), US Treasury (yields), Yahoo Finance daily data (VIX, stocks, currencies, futures, Nikkei; bitcoin at the UTC daily close). We computed the percentages. US markets were closed on Thursday for Thanksgiving, and Friday was a half-day session.

## 1. Huang returns, and Nvidia adds about $950 billion in a day

On Monday, Nvidia announced that its board had voted unanimously to reinstate Jensen Huang as president, CEO and director, effective immediately. He resigned on November 12, and as recently as November 17 the board chair said it did not intend to bring him back. In its statement, the board said it had received input from senior levels of the US government and was confident his return "poses no national security risk". An independent committee's investigation will continue, the board has formed a national security and export control committee, and Nvidia is searching for a chief compliance officer (Nvidia). President Trump told CNBC, "I made the deal."

The stock closed 31.5% higher at $165.05. That added about $950 billion of market value, the largest one-day gain for any company on record, according to NBC News. The S&P 500 rose 4.7% and the Nasdaq Composite 6.5%, their best day since April 2025.

The rally did not hold. Nvidia fell 5.9% on Tuesday, and on Wednesday it traded more than 9% below Tuesday's close before finishing down 3.9%. By then it had given back about 40% of Monday's gain. It still ended the week up 19.9%. On Tuesday, Huang told staff he would not set out a succession plan, CNBC reported, which revived concern about how much the company depends on one person.

### Why systematic traders care

- **One headline can reset a week.** The S&P 500 gained more on Monday than in the rest of the week combined. A strategy that was short over the weekend took the full hit. Weekend and overnight gap risk belongs in your backtest, not just intraday moves.
- **Large gaps are rare, so samples are thin.** A 31.5% one-day move in a mega-cap stock may appear once or not at all in a typical test window. Our post on [hidden tail risk](/blog/high-win-rate-hidden-tail-risk) shows how a strategy can look safe until a move like this arrives.

## 2. Wednesday: tariffs, hot inflation and an intraday reversal

Three pieces of news landed on Wednesday morning:

- **Tariffs.** The Trump administration proposed new Section 301 tariffs on 14 economies, including China, the EU, Japan and India, after an investigation into what it calls excess manufacturing capacity. Trade Representative Jamieson Greer told CNBC that most rates range from 15% to 20%, that many work as a "top up" on existing duties, and that they are not likely to take effect for months. China faces a 20% rate on top of roughly 25% existing tariffs; it called the overcapacity claims a "false issue" (CNBC, Al Jazeera).
- **Inflation.** The PCE price index, the Fed's preferred gauge, rose 3.8% from a year earlier in October, in line with forecasts. Core PCE rose 3.3%, 0.1 point above forecasts (CNBC).
- **Growth.** The second estimate of third-quarter GDP showed 4.3% annualized growth, revised up 0.9 percentage point from the advance estimate (BEA).

The S&P 500 fell as much as 3.2% and the VIX touched 34.95 during the day. Then buyers stepped in: the index closed down only 0.3%, and the Dow ended higher (AP). A quarter-point Fed hike on December 9 stayed fully priced in, CNBC reported, while traders cut the odds of a third hike in 2027 to about one in three.

### Why systematic traders care

- **A close-to-close backtest hides intraday risk.** On daily closes, Wednesday looks like a quiet -0.3% day. In a hypothetical example, a long position with a stop 2% below Tuesday's close would have been stopped out and missed the recovery. If your strategy uses intraday stops, test it on intraday data.
- **Several releases in one morning stack the risk.** Tariffs, PCE and GDP all hit within hours. Spreads usually widen around big releases, so check how your [trading costs](/blog/trading-costs-spread-commission-slippage) behave at those times.

## 3. Bitcoin's eighth weekly loss as fund outflows set a record

From Friday to Friday (UTC closes), bitcoin rose 1.8% to $59,866, with a wide range in between: it traded near $64,480 on Monday and dropped to about $57,240 on Wednesday before short covering lifted it back above $60,000 on Thursday (Anadolu Agency). On the Monday-to-Sunday weekly candle, which closed on November 29 about 2% lower in our calculation, CoinDesk counts eight straight weekly losses, the second-longest losing streak on record. The price is down about 23% in November, on course for its worst month since June 2022.

US spot bitcoin ETFs had $1.64 billion of net outflows in the four-day trading week. That took November's total to $5.78 billion, above the previous monthly record of $4.51 billion set in June, according to TokenPost, and CoinDesk also called it a record. Spot ether ETFs had net outflows for a ninth straight week.

### Why systematic traders care

The stock rebound barely reached crypto: the Nasdaq gained 6.7% while bitcoin rose 1.8% and its funds kept losing assets. If you size a portfolio on the assumption that two markets move in step, check how they behaved in weeks like this one; see [correlation decides your real risk](/blog/strategy-correlation-portfolio-risk).

## 4. Oil: Brent's first weekly gain of November

Brent crude ended a three-week losing streak and posted its first weekly gain of the month, Reuters reported. Attacks on tankers in the Strait of Hormuz and strikes on Saudi energy infrastructure, including a projectile that hit the Jazan refinery on Thursday, put supply back in focus. January Brent futures settled at $95.44 on Friday, up 3.1% for the week.

On Sunday, OPEC+ kept its output targets unchanged for the first quarter of 2027 but did not set quotas for later in 2027 after Iraq challenged a review of members' production capacity. The group said it would decide at its next meeting in June 2027, or earlier if conditions permit (CNBC, citing Reuters).

### Why systematic traders care

Oil now moves on attack headlines that can arrive at any hour. For commodity strategies, that means more gap risk and wider stops; with fixed-fractional sizing, a wider stop means a smaller position for the same risk. Our guide on [how much to risk per trade](/blog/how-much-to-risk-per-trade) shows the math.

## The week ahead: what is still uncertain

- **Nvidia in Washington.** Huang is scheduled for closed-door interviews with three House committees on December 1, and Nvidia's general counsel appears on December 2 (House Foreign Affairs Committee). A public Senate Banking Committee hearing is set for December 3, the same week as Nvidia's GTC conference in Washington.
- **Jobs report, Friday December 4** at 8:30 a.m. ET (BLS), the last major labor data before the Fed.
- **Fed, December 8–9:** a quarter-point hike is priced in; the path for 2027 is still debated.
- **Tariffs:** the Section 301 rates are proposals, and timing and final rates may still change.

## Sources

- AP via WTOP, index closes: [Nov 23](https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-monday-11-23-2026/), [Nov 24](https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-tuesday-11-24-2026/), [Nov 25](https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-wednesday-11-25-2026/), [Nov 27](https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-friday-11-27-2026/)
- [Fox Business: weekly gains](https://www.foxbusiness.com/markets/wall-street-stages-major-comeback-thanksgiving-shortened-trading-week)
- [Nvidia: Huang reinstated](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)
- CNBC: [Trump and Huang](https://www.cnbc.com/2026/11/23/trump-nvidia-jensen-huang.html), [tech selloff](https://cnbc.com/2026/11/25/nvidia-ai-stock-tech-selloff.html), [tariffs](https://www.cnbc.com/2026/11/25/us-tariffs-trump-section-301.html), [PCE](https://www.cnbc.com/2026/11/25/pce-inflation-report-october-2026.html), [OPEC+](https://www.cnbc.com/2026/11/29/opec-oil-output-iran-war.html)
- [NBC News: Nvidia's record day](https://www.nbcnews.com/business/markets/stocks-rebound-ai-tech-selloff-nvidia-rcna610833)
- StockAnalysis: [Nvidia, Nov 25](https://stockanalysis.com/news/nvidia-gives-back-half-huang-rally), [Nov 27](https://stockanalysis.com/news/sp-500-caps-best-week-in-over-a-year/)
- [Al Jazeera: tariff reactions](https://www.aljazeera.com/economy/2026/11/25/world-reacts-to-trumps-new-tariffs-as-us-stocks-tumble)
- [BEA: Q3 GDP](https://www.bea.gov/news/2026/gdp-second-estimate-and-corporate-profits-3rd-quarter-2026)
- [US Treasury: yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202611)
- CoinDesk: [ETFs, Nov 26](https://www.coindesk.com/daybook-us/2026/11/26/bitcoin-etfs-are-bleeding-cash-and-the-fed-is-unlikely-to-help), [bitcoin, Nov 30](https://www.coindesk.com/markets/2026/11/30/bitcoin-set-for-november-drop-as-stocks-rebound-options-traders-turn-to-puts)
- [TokenPost: ETF flows](https://tokenpost.com/news/investing/64472)
- [Anadolu Agency: bitcoin](https://www.aa.com.tr/en/economy/bitcoin-climbs-back-above-60-000-on-short-covering-after-sharp-sell-off/4138234)
- [Reuters via CNA: oil](https://www.channelnewsasia.com/business/oil-notches-first-weekly-gain-in-november-supply-fears-6586546)
- [House committees: Huang](https://foreignaffairs.house.gov/news/press-releases/jensen-huang-and-nvidia-agree-to-appear-before-congress)
- [Yahoo Finance: Congress and GTC](https://finance.yahoo.com/markets/stocks/articles/nvidia-stock-congress-gtc-collide-105002858.html)
- [BLS: jobs report schedule](https://www.bls.gov/schedule/news_release/empsit.htm)
- Yahoo Finance data: [NVDA](https://finance.yahoo.com/quote/NVDA/history/), [SOX](https://finance.yahoo.com/quote/%5ESOX/history/), [VIX](https://finance.yahoo.com/quote/%5EVIX/history/), [BTC](https://finance.yahoo.com/quote/BTC-USD/history/), [DXY](https://finance.yahoo.com/quote/DX-Y.NYB/history/), [USD/JPY](https://finance.yahoo.com/quote/JPY%3DX/history/), [gold](https://finance.yahoo.com/quote/GC%3DF/history/), [Brent](https://finance.yahoo.com/quote/BZF27.NYM/history/) and [Nikkei](https://finance.yahoo.com/quote/%5EN225/history/)
