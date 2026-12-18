Is your best cloud backtest ready to trade live? In Period Trader, a saved result and permission to place real orders are two different things.[1][3] The Windows update gives you a place to see what lies between them: the deployment review for an eligible result.[1]

## Why a winner can stay on the research board

You can start cloud research from the dashboard without placing a real order. The work can continue when your PC is off, but that does not turn a research job into a trading bot. A candidate that ranks well in testing can still fail the checks needed for live deployment. Period Trader can save a candidate that falls short and keep testing rather than treating that saved result as permission to trade. Simulated capital cannot fund a live deployment.[1][3]

The difference matters if you use **Stop at first champion**. Cloud research now keeps testing when the candidate fails its live checks. If an older job stopped on a result that was never verified for live trading, you can resume it and keep searching without starting over. The research card can also indicate when a bot actually is trading in the cloud, a different state from having a candidate to review.[1][2]

## What you see before you authorize trading

Starting with v1.1.455 on Windows, open the eligible cloud research card and choose **Review cloud deployment**. Verify your account in the browser, then return to the review. Signing in is not authorization to trade: you can read the proposed terms without enabling live trading.[1]

The review shows the risk target and position-size limit alongside the stop and target rules. It distinguishes supported fixed exits from trailing exits, so you can check whether the exit is meant to stay fixed or follow the saved strategy. The risk target is not a cap on what you could lose: the review warns that stops can slip. Trading is enabled only after a separate confirmation. If you only want to see what the candidate would use, the review is the place to stop.[1]

## What stopping new entries leaves open

If a cloud bot is already enabled, Windows offers a separate **Stop cloud entries** action. It stops new entries and trailing updates, but does not close an existing position or cancel its resting protection. Stopping the bot from entering and closing a position are separate actions. After stopping entries, check whether a position is still open rather than assuming the account is flat.[1]

## Other changes you can see on the dashboard

- **Notifications and Help:** Notifications keeps a history of alerts, trades, research and deployments. You can hide an item or clear the visible inbox and restore items from **Hidden**. Hiding the history entry does not switch off a price alert; those are managed from the chart bell. In **Help**, you can report a problem, attach a screenshot or recording, and follow its status in **My reports**.[2][3]
- **Tours and Journal:** Short English and Spanish clips are available across the nine walkthroughs under **Tour**. You can open a larger player without losing your place, and the written steps still work offline. The Journal's **More filters** menu now stays open when the view refreshes.[2]
- **Accounts across screens:** Drag account names to reorder the dashboard. Drawings follow the instrument across timeframes and linked phones. A Bybit account or Hyperliquid wallet connected on both Windows and your phone now shows once in the mobile app with version 1.8.5 or later. Placing a manual trade from the phone still requires the phone's own connection.[3][5]

## A missing reading is not a zero

The PeriodTrader Exchange account display now includes the trading balance and the full total. A balance it can't read shows a dash rather than a false zero.[7] During research, rule-read errors now distinguish an unavailable connection from a refusal.[6][8] If PeriodTrader Exchange is briefly unavailable while the app reads a market's trading rules, research waits two seconds and tries that read once more. A refusal is not retried. This is a retry of a data read, not of a trade.[4]

Two quieter fixes affect error reports: cleanup no longer logs a failure just because an old backtest folder is already gone, and stopping the app outside its normal shutdown no longer reports research-worker messages as app errors. Research charts also use the correct account history, and the heatmap doesn't present a live market summary when quotes are missing.[3][4][8]

## Sources

- [1] [Period Trader v1.1.455](https://github.com/Nesmill/period-trader/releases/tag/v1.1.455)
- [2] [Period Trader v1.1.454](https://github.com/Nesmill/period-trader/releases/tag/v1.1.454)
- [3] [Period Trader v1.1.453](https://github.com/Nesmill/period-trader/releases/tag/v1.1.453)
- [4] [Period Trader v1.1.452](https://github.com/Nesmill/period-trader/releases/tag/v1.1.452)
- [5] [Period Trader v1.1.451](https://github.com/Nesmill/period-trader/releases/tag/v1.1.451)
- [6] [Period Trader v1.1.450](https://github.com/Nesmill/period-trader/releases/tag/v1.1.450)
- [7] [Period Trader v1.1.449](https://github.com/Nesmill/period-trader/releases/tag/v1.1.449)
- [8] [Period Trader v1.1.448](https://github.com/Nesmill/period-trader/releases/tag/v1.1.448)
