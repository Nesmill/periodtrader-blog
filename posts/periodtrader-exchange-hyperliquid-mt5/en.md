Fifty updates shipped in the week since our last product post, from 1.1.381 to 1.1.430. The biggest addition is **PeriodTrader Exchange**, an account you open inside the app. Hyperliquid gets wallet connect and every chart order type, MT5 gets a built-in login and a way to manage several trades as one, and layered bots get a drawdown stop. Here is what changed, grouped by theme.

## PeriodTrader Exchange: an account inside the app (1.1.400 to 1.1.428)

PeriodTrader Exchange is powered by Whop. You open it from the Broker screen with one checkbox, and your PeriodTrader licence connects it, so there is no API key to create or paste. Whop holds the money (the account is custodial), and the perpetuals you trade there are Hyperliquid's.

### What you can do with it

- **Deposit** by crypto (choose the network and coin, then send to one address with a QR code) or by bank transfer after a one-time identity check. **Withdraw** through Whop's payout page.
- **Trade perpetuals** on crypto, stocks and commodities from the chart. The market list shows only the markets PeriodTrader Exchange actually offers, under short names such as BTC-USDC or TSLA-USDC.
- **Buy stock tokens** by USD amount from the new Stocks section of the market list (Apple, Tesla, Nvidia, SPY, QQQ and more). Picking a stock opens its chart: candles from the stock's perpetual, plus yellow lines for the token's own price, the estimated buy and sell after the spread, and your average entry. The app notes that buying and then selling a stock token costs about 3% round trip, and stock tokens are never used by bots or research.

When a deposit arrives you get a notice in the app, a message in your Whop chat and an email. The top bar shows the balance, positions and unrealized P&L as soon as the account is open, and the risk protections count deposits and withdrawals as money moved, not as trading losses.

### Wallet vs trading balance

The account has two pots: the **wallet** pays for stock tokens and the **trading balance** funds perpetuals. Early on, each perpetual order could pull its own money from the wallet, and each pull cost about $1.24 without saying so. Since 1.1.427 that no longer happens. The chart shows both balances with a **Move funds** button: move what you plan to trade once, and an order the trading balance cannot cover is not sent and tells you why. The account panel also lists the trading fee (0.145% per fill at the time of writing), so you can include it in your own cost math.

## Hyperliquid: wallet connect, every order type, USDC everywhere

- **Connect with your wallet** (Phantom, MetaMask or Rabby) instead of typing keys. A wallet that has never used Hyperliquid gets a deposit guide with pictures, and the page carries on by itself once the first deposit arrives.
- **Stock and commodity perpetuals** are tradable next to crypto.
- **Every order type from the chart ticket** (1.1.413): Market, Limit, Stop and Stop-limit. A limit order can carry SL/TP, which Hyperliquid places when it fills; for stop and stop-limit orders the ticket says up front that Hyperliquid does not allow SL/TP on them. Working orders can be moved or cancelled from the chart.
- **Add to an open position** (1.1.414 and 1.1.415): a same-direction market order on your own position now adds to it, as it already did on Bybit. This also works on Binance and Bitunix. On Hyperliquid an SL/TP set on the add moves the levels of the whole position, on Bitunix the SL/TP are resized to the whole position, and on Binance the existing SL/TP already cover the added size and an add cannot move them.
- **USDC, named as the exchange names it**: pairs read BTC-USDC instead of BTCUSDT, and balances, bot cards, the Trade Journal and each bot's results show net result and fees in USDC.
- **Steadier charts**: quiet markets no longer flip to "Unverified bars".

Trades on Hyperliquid through PeriodTrader carry a **PeriodTrader fee of 0.05% per fill** since 1.1.407 (it was 0.03%). You approve it in your wallet, and backtests and break-even prices include it. Without the approval your orders still go through, without the fee.

### Partner perks

Logging in with Bybit, opening a PeriodTrader Exchange account with at least $10, or connecting Hyperliquid with your wallet (fee approved, at least $10 in the account) now unlocks the partner perks: up to 4 extra research bots on the Free plan and 200 AI creation credits every 7 days for creating strategies and AI indicators. Unused credits do not roll over, and the perks do not stack across partners.

## MT5: log in from the app and manage trades as one

- **Built-in login**: Broker > MetaTrader 5 lets you search your broker, pick the server and log in with your account number and password. Since 1.1.416 the account is used right away in the top bar, charts and bots. You can also switch to a different account or disconnect, which waits until no MT5 bot is running and no trade is open. While no MT5 account is connected, MT5 is hidden from the symbol list, watchlists and heatmap.
- **Every symbol your broker offers** (1.1.383): forex, metals, indices, shares, ETFs, energies and crypto CFDs, searchable by category, not only MetaTrader's Market Watch. Opening one that is not loaded yet loads it for you.
- **Manage as one trade** (1.1.381): right-click the chart to treat several manual MT5 buys (or sells) on one symbol as one trade, with one average entry, one SL/TP and one close. A new manual trade you add gets the group's SL and TP within a second. Bot trades are never included.

## Layered bots: a drawdown stop and smarter baskets

Layered (averaging) bots add entries as price moves against the first one, which makes a basket's worst case the thing to watch. This week they got several safeguards:

- **Drawdown stop** (1.1.390): close every layer when the account has fallen a set % since the basket opened, then keep trading with the next signal. New layered bots use 50% unless you choose another level, and 0 turns it off. The backtest applies the same rule, so the research shows its effect.
- **Basket take-profit in your unit** (1.1.397): %, pips, ticks, points, price distance or money on the whole basket, or Auto. On forex the take-profit and layer spacing are now tested as fractions of each market's typical daily move; before, crypto-sized values (about 330 pips on EURUSD) kept baskets open for weeks.
- **First-entry trailing**: once the first entry is in profit by a chosen number of ATR, its take-profit is removed and the stop follows price. If another layer fills first, trailing turns off.
- **Fixes**: short baskets now open with a short bracket, adds work again after a refused add and on every new basket, minimum-sized adds keep a 5% margin over the exchange minimum, and a bot that finds a better backtest only switches once the whole basket has closed.

## Research: safer defaults and one number

- **3x leverage by default** (1.1.385): new crypto research bots use 3x unless you choose another, from the form or the AI chat. Before, a bot created without a choice could be backtested at 100x, where a move of about 0.5% liquidates the trade before the strategy's own stop. Settings → Default leverage sets your own default.
- **Your account balance**: research bots backtest on your account balance (rounded up to the next 1,000) unless you ask the AI for another amount.
- **One best result everywhere** (1.1.386): the card, side panel and Details show the same best backtest and the same PnL %.
- **All settings tested** (1.1.389): a bot that has tried every setting it is allowed says so, with **Widen sweep** and **Change with AI**, instead of re-running identical backtests. All backtests folds identical copies into one row.
- **View on chart** draws a backtest's entries and exits again, switches to the backtest's own market, and now works for prop-firm research too.

## Journal, chart and everyday fixes

- **Trade Journal for every account** (1.1.422): MT5, Bybit, Binance, Hyperliquid and PeriodTrader Exchange, one at a time or side by side in their own currencies. Other accounts load in the background so the journal stays fast.
- **Bar replay**: hide the later candles and play them back one by one to practise reading a chart.
- **Web terminal**: browser bots can use the platform's own Trailing Stop order (TopstepX), and prop research tests the same order.
- **Structured Earn**: Windows notifications when the Earn bot enters, fails or settles; Bybit Earn invests again after VIP-only products were filtered out.
- **Start-up**: the window opens at once on a loading screen. New installs start in Spanish, and the AI chat replies in the language you write in.

## Removed

OKX, Bitget and BingX are no longer offered: bots that used them show an error and never trade, and your saved data is kept. Ultra swarm trading has also been removed.

> The common thread: more places to trade from one app, and fewer silent surprises. Fees and money moves are stated up front, layered baskets have a hard stop, and research no longer starts from risky defaults.
