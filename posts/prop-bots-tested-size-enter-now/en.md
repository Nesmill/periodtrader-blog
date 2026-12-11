Seventeen updates shipped in the week since our last product post, from 1.1.431 to 1.1.447. Most of them close the gap between what research tests and what a bot actually trades: prop research bots now run the exact setup and contract size that tested best, browser bots get a safer order flow with an **ENTER NOW** button, and crypto research sizes positions the way the live bot does. Here is what changed, grouped by theme.

## Prop research bots trade what the research tested (1.1.435 to 1.1.447)

Prop research searches for setups that pass a prop firm's challenge rules. Until now, the bot you activated from that research could end up running a simpler setup than the one ranked first. That is fixed.

- **The #1 setup, with all its rules.** The prop research bot now deploys the research's top setup including its daily trend filter, recovery size, day stop and stop at target. The bot card and the Top 3 say which setup is deployed and, when a higher one is skipped, why. A setup is never skipped silently.
- **Contract size is part of the search.** Each fixed-contract setup is tested from 1 contract up to the firm's limit for the account, and the bot trades the size that passed best. The size shows in the Top 3, on the bot card and in the activation confirmation.
- **Dollars come from your account's contract.** Prop results are now priced with the prop account's own contract (for example MNQ at $2 a point), not with the CFD values of the market that generates the signals. Results computed the old way show a banner with a re-run button, and the bot does not deploy from them. Starting the app also no longer writes your MT5 broker's contract values into running prop research.
- **Short challenges.** Prop research can test two- and three-trading-day challenge windows and ranks them by winning closed trades from non-overlapping attempts.
- **View on chart, side by side.** For a deployed prop setup, View on chart shows its backtest as dashed lines next to the bot's own live trades as solid lines. The replay uses the exact setup tested, with whole contracts, firm fees and the daily flat time.
- **Safer switching.** A running bot can switch to a better approved setup only after the app verifies the account, the instrument and that there are no open positions or pending orders. Stopped bots stay stopped.

The AI chat also checks that a prop signal market exists on your MT5 broker before proposing research, and when signal history is missing the job suggests a market that has data instead of failing silently.

## Browser bots: one order attempt per signal and ENTER NOW (1.1.433 to 1.1.447)

Browser bots trade web platforms such as TopstepX through the app's Web Terminal. This week's changes make them more predictable when something goes wrong.

### One attempt, then read-only

An automatic browser bot makes **one order attempt per signal**. Inside that attempt it may press once more only if the platform's order list shows no order at all from the first press. After that, the bot never orders again for that signal by itself: it only reads the order list. While a fill is unconfirmed, the bot blocks new entries until the platform read, or your own check on the card, settles it.

### ENTER NOW for missed entries

When a signal's order fails, the platform is signed out, the order does not fill, or prices were missing when the candle closed, the card keeps that entry for 6 candles (same day) and shows how far price has moved since the signal. One tap on **ENTER NOW** places one order with the bot's own size, stop and target rules; **DISMISS** removes it. It is not offered when the bot's limits, its hours or the price (already past the stop or target) don't allow the entry.

### Fixes that matter

- A candle is judged only on its final prices. Before, a bot could judge a candle a second or two before it closed, using a price from earlier in the candle.
- A filled order is no longer booked as "daily loss limit hit" just because the AI's answer mentioned the limit.
- A short price outage is retried every 20 seconds. The bot alerts once only if the outage lasts 2 minutes or a candle closes meanwhile.
- **AI execution is back as an explicit choice.** You can pick it on the bot card or when activating a prop research bot. It uses AI credits; new Script bots never fall back to paid AI, and TopstepX script execution requires a verified driver.

## Crypto research: more markets, sizing closer to live (1.1.432 to 1.1.447)

- **More perpetuals.** Research and deployment on PeriodTrader Exchange now work on every listed perpetual market. Research also recognizes listed cross-margin perpetuals on Hyperliquid's main exchange, including NEAR, ENA, STRK and ZEC, using their native size and leverage rules. Markets whose collateral or rules can't be verified stay blocked, with the reason shown, and no simulated results are substituted.
- **The 25% exposure cap.** Live crypto bots cap each position at 25% of the account. Crypto research now applies the same cap, so results match what the bot would trade on Hyperliquid, PeriodTrader Exchange, Bybit and Binance.
- **24 new starter strategies.** You can also save research paused, without starting a worker, and review a specific revision of a custom strategy before using it.
- **Recovery research.** All Recovery can compare compatible strategies on SOLUSDT with 90 days of 15-minute candles and a 4% peak drawdown stop. New Recovery runs can stop one cycle without ending the whole backtest; older results keep their original stop and are not mixed in.
- **Clear status.** Failed research no longer looks idle: the list and details show why it stopped. Four strategies that can't yet use exchange order-size rules are skipped in exchange research instead of failing every test.
- **Exchange minimums.** When a small-risk crypto order falls below the exchange's minimum order value, it is raised to that minimum if that stays within the bot's risk limit; otherwise the entry is skipped with a clear reason.
- **Range tests from chat.** You can ask the AI chat to test take-profit, stop-loss and trailing ranges on supported strategies. An approved edit starts a research revision and doesn't change open trades.

> Research is only useful if it describes what the bot will really do. Contract values, exposure caps, exchange minimums and fees are now modeled the same way in both places.

## Phones and the Web Terminal (1.1.441 to 1.1.446)

- **Sign-in links your phone.** A phone signed in with your PeriodTrader account now connects to your PC automatically with full access. You manage or remove phones under Settings → Account → Phones; the old pairing codes are gone. The phone app with sign-in was still in private testing when this feature arrived.
- **View your Web Terminal on iPhone.** You can share an already open TopstepX page with a linked iPhone. Sharing stays off until you enable it on the PC, and you choose view only or allow scrolling. The phone can't click site controls, type or place orders through this view.

## Chart and everyday reliability (1.1.431 to 1.1.446)

- **Position size counts fees.** The order ticket's size now includes the venue's trading fees, so the risk you choose includes them.
- **Closed means gone.** A position you close in the app leaves the positions list, the chart and the bot cards as soon as the venue confirms the close.
- **One copy per data folder.** A second copy of the app on the same data now refuses to start, so two copies can't run the same bots twice.
- **MT5 stays connected** when the app's processes are force-closed as a group.
- **A tidier chart.** A compact ticket, a dismissible balance notice, and unconfirmed candle history shown as a small History chip instead of a banner.
- **Exchange funding.** Settings and the chart share deposit and transfer controls, and a wallet move shows as complete only when its receipt is confirmed.
- **No false reports.** Closing the app while research runs no longer files error reports.

## AI credits

Version 1.1.447 prepares a new allowance: 5,000 AI credits every month that refill automatically, plus 2,000 perk credits usable on any AI feature, shown as whole numbers. The new amounts depend on a server rollout, so the Windows update alone doesn't change your quota.

## Checking your version

Settings shows your installed version and a button to check for updates now. Every change above is also listed in the app's What's new notes, in English and Spanish.
