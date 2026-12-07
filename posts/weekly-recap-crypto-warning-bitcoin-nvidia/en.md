Last week (November 30 – December 4, 2026) the S&P 500 ended almost exactly where it started, down less than 0.1%. Bitcoin did not: it fell 24% after US security agencies said AI companies had found weaknesses in some of the cryptography in use today. Nvidia lost 7.8% as its CEO testified before Congress and the company missed the deadline for its quarterly report, and a surprise drop in US jobs came days before an expected Fed rate hike.

Below: what changed, why systematic traders should care, and what is still open.

## The week in numbers

| Market | Close, Fri Dec 4 | Change vs. Fri Nov 27 |
|---|---|---|
| S&P 500 | 7,297.07 | -0.01% |
| Nasdaq Composite | 24,186.78 | +0.2% |
| Dow Jones Industrial Average | 50,760.79 | -0.03% |
| Cboe Volatility Index (VIX) | 21.67 | -9.0% |
| Nvidia (NVDA) | $138.81 | -7.8% |
| PHLX Semiconductor Index | 9,362.48 | +1.9% |
| US 10-year yield (Cboe index) | 5.02% | +9 bp |
| US Dollar Index | 104.90 | +0.9% |
| USD/JPY | 160.94 | +1.0% |
| Gold futures | $3,783.30 | +3.9% |
| Bitcoin (USD) | $45,358 | -24.2% |
| Ether (USD) | $1,412 | -15.0% |
| Nikkei 225 (Japan) | 59,944.73 | +2.1% |

Data: AP (US indices), Yahoo Finance daily data (everything else; bitcoin and ether at the UTC daily close). We computed the percentages.

## 1. A cryptography warning sends bitcoin down 24%

The sequence ran over five days:

- **Monday, November 30.** Anthropic published theoretical research on lattice-based cryptography, the math behind newer "post-quantum" standards. The company said the results have no practical, real-world consequences for today's security systems (Unchained, Al Jazeera).
- **Wednesday, December 2.** In a joint statement, the Office of the National Cyber Director, the NSA and CISA said US AI developers had disclosed discoveries "that impact the security of some cryptography currently in use". Their assessment was that these advances "do not present an immediate and widespread threat", but they urged a faster upgrade. The NSA told owners of national security systems to accelerate the move to post-quantum cryptography. A group of large tech companies, including Amazon, Apple, Google, Microsoft, Anthropic and OpenAI, backed the guidance.
- **Thursday, December 3.** The agencies did not say which systems were affected, and markets filled the gap. Bitcoin and Ethereum sign transactions with elliptic-curve cryptography, and Cloudflare's CEO wrote that users should assume RSA and elliptic-curve systems are affected (Euronews). Bitcoin fell as low as about $50,800, its lowest level since August 2024 (CoinDesk), and more than $1 billion of leveraged long positions were liquidated in four hours, according to CoinGlass data cited by Euronews.
- **Friday, December 4.** The slide continued as US stocks fell. Bitcoin closed the UTC day at $45,358 after trading as low as $41,949. That evening, Anthropic and OpenAI said in a joint statement that the weaknesses they found are in the underlying mathematics, do not affect NIST's post-quantum standards, are not an immediate threat to the public and are unrelated to Anthropic's lattice papers. They said they are not publishing their methods.

Nothing made public so far shows that Bitcoin's security has been broken, CoinDesk reported, and CoinShares' head of research said there has been "no demonstrated attack". But the details sit in briefings that outside cryptographers have not seen. Bitcoin touched $40,864 on Saturday and closed Sunday at $46,409.

### Why systematic traders care

- **This is a new kind of risk event.** It was a warning with no details. A strategy tested on 2024–2026 data has never seen one, so its backtest says nothing about how it behaves in this kind of move. Our post on [hidden tail risk](/blog/high-win-rate-hidden-tail-risk) explains why rare moves dominate results.
- **Stops do not guarantee the exit price.** In a liquidation cascade, price can jump past a stop level, and the fill can be far worse than planned. Test with realistic [slippage](/blog/trading-costs-spread-commission-slippage), not with fills exactly at the stop.
- **Volatility changed the math on position size.** With fixed-fractional sizing, a stop that must be twice as wide means half the position for the same risk. See [how much to risk per trade](/blog/how-much-to-risk-per-trade).

## 2. Nvidia: two days of hearings, then a late quarterly report

Jensen Huang, back as Nvidia's CEO since November 23, spent much of the week in Washington. On Wednesday, AP reported that Nvidia fell after congressional leaders called his testimony the day before, which ran about 12 hours, evasive. On Thursday he testified before the Senate Banking Committee and will answer follow-up questions in writing within 30 days (TechPolicy.Press transcript).

On Friday, Nvidia filed a notice with the SEC (Form 12b-25) saying it cannot file its quarterly report for the period ended October 25 on time. According to the filing:

- the board's independent investigation of Huang, opened on November 8, is ongoing and also reviews possible violations of export control rules;
- Nvidia identified material weaknesses in its internal control over financial reporting, saying senior management "failed to set an appropriate tone at the top";
- earlier conclusions that those controls were effective, including the auditor's report on them in the last annual report, "should no longer be relied upon";
- the company is re-evaluating certain shipments of controlled products in Taiwan and intends to file within the extension period.

The filing says these weaknesses did not result in a misstatement of previously issued financial statements. CNBC noted that it is the first time since September 2006 that Nvidia has missed a quarterly filing deadline. The stock fell 7.8% on Friday, 11.4% below Tuesday's close. AP reported that the S&P 500 fell 1.5% even though more stocks in the index rose than fell, with Nvidia the heaviest weight.

### Why systematic traders care

- **One stock can move the index.** If you trade index futures or CFDs, concentration risk is part of the instrument.
- **Reported data can change after the fact.** When a company says earlier control conclusions should not be relied upon, fundamental data may be revised later. A backtest that uses today's revised figures for past dates is a form of [look-ahead bias](/blog/lookahead-survivorship-bias).

## 3. Yields cross 5%, jobs fall, and the Fed meets this week

On Tuesday the US 10-year Treasury yield rose 13 basis points to 5.056%, back above 5% for the first time since November 20 (CNBC); Trading Economics linked the move to stronger-than-expected data and higher oil prices.

Friday's jobs report then surprised in the other direction. Nonfarm payrolls fell by 6,000 in November against a consensus forecast of an 86,000 gain, the first job losses since July (CNBC, The Guardian). September and October were revised down by a combined 78,000 jobs. The unemployment rate fell to 4.0% from 4.1%, but CNBC noted that the labor force shrank by 178,000. Average hourly earnings rose 3.0% from a year earlier, the slowest pace since May 2021, according to The Guardian.

The 10-year yield fell 6 basis points to 5.016% and the 2-year yield to 4.804% (CNBC). A quarter-point hike at the Fed meeting on December 8–9 is still widely expected, which would lift the target range to 4.00%–4.25%; after the report, market pricing leaned further toward a quarter point rather than a half point, according to CME FedWatch data cited by CNBC.

### Why systematic traders care

- **Flat weeks can hide big days.** The S&P 500 finished the week down 0.42 points, but it moved 1.5% in a single session. A strategy judged on weekly closes would miss the risk its stops actually faced.
- **Correlation is not fixed.** Stocks were flat while bitcoin lost 24%. If your portfolio assumes crypto and tech move together, a week like this tests that assumption; see [correlation decides your real risk](/blog/strategy-correlation-portfolio-risk).

## The week ahead: what is still uncertain

- **Fed decision, Wednesday December 9** at 2:00 p.m. ET, with new projections. The November CPI report comes the next morning, December 10, so the Fed decides without it.
- **Broadcom** reports fiscal fourth-quarter results after the close on December 9 (Kiplinger).
- **Nvidia's quarterly report:** the company says it will file within the extension period; the investigation and the Taiwan shipment review are not finished.
- **Cryptography:** the affected systems have not been named publicly, and the labs say they will not publish their methods. Further statements could move crypto prices in either direction.

## Sources

- AP via WTOP, index closes: [Nov 30](https://wtop.com/national/2026/11/how-major-us-stock-indexes-fared-monday-11-30-2026/), [Dec 1](https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-tuesday-12-1-2026/), [Dec 2](https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-wednesday-12-2-2026/), [Dec 3](https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-thursday-12-3-2026/), [Dec 4](https://wtop.com/national/2026/12/how-major-us-stock-indexes-fared-friday-12-4-2026/)
- [CISA: ONCD, NSA and CISA joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- Anthropic: [industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), [Anthropic and OpenAI statement](https://www.anthropic.com/news/joint-statement-cryptography)
- [Unchained: bitcoin and the NSA guidance](https://unchainedcrypto.com/bitcoin-plunges-10-as-nsa-big-tech-urge-quantum-proof-encryption/)
- [Euronews: bitcoin two-year low](https://www.euronews.com/2026/12/03/bitcoin-plunges-to-two-year-low-after-nsa-warns-ai-discoveries-threaten-cryptography)
- [Al Jazeera: encryption warnings](https://www.aljazeera.com/economy/2026/12/3/bitcoin-plunges-on-encryption-warnings)
- CoinDesk: [Dec 3](https://www.coindesk.com/business/2026/12/03/bitcoin-slid-on-a-cryptography-warning-that-never-said-which-systems-were-at-risk), [Dec 4](https://www.coindesk.com/markets/2026/12/04/bitcoin-adds-to-plunge-falling-under-usd50-000-for-first-time-in-nearly-three-years)
- [SEC: Nvidia Form 12b-25](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
- [TechPolicy.Press: Senate hearing transcript](https://www.techpolicy.press/transcript-of-nvidia-ceo-jensen-huangs-testimony-before-the-senate-banking-committee/)
- CNBC: [Nvidia filing](https://www.cnbc.com/2026/12/04/nvidia-says-quarterly-earnings-filing-will-be-delayed.html), [yields Dec 1](https://www.cnbc.com/2026/12/01/treasury-yields-bonds-fed.html), [jobs](https://www.cnbc.com/2026/12/04/jobs-report-november-2026-.html), [yields Dec 4](https://www.cnbc.com/2026/12/04/treasury-yields-bonds-fed.html)
- [The Guardian: November jobs](https://www.theguardian.com/business/2026/dec/04/us-jobs-unemployment-november)
- [Trading Economics: 10-year yield](https://tradingeconomics.com/united-states/government-bond-yield/news/605997)
- [Federal Reserve: FOMC calendar](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- [Markets Unpacked: December calendar](https://www.marketsunpacked.com/2026/11/december-2026-economic-calendar-dates.html)
- [Kiplinger: earnings calendar](https://www.kiplinger.com/investing/stocks/17494/next-week-earnings-calendar-stocks)
- Yahoo Finance data: [NVDA](https://finance.yahoo.com/quote/NVDA/history/), [SOX](https://finance.yahoo.com/quote/%5ESOX/history/), [VIX](https://finance.yahoo.com/quote/%5EVIX/history/), [10-year](https://finance.yahoo.com/quote/%5ETNX/history/), [BTC](https://finance.yahoo.com/quote/BTC-USD/history/), [ETH](https://finance.yahoo.com/quote/ETH-USD/history/), [DXY](https://finance.yahoo.com/quote/DX-Y.NYB/history/), [USD/JPY](https://finance.yahoo.com/quote/JPY%3DX/history/), [gold](https://finance.yahoo.com/quote/GC%3DF/history/) and [Nikkei](https://finance.yahoo.com/quote/%5EN225/history/)
