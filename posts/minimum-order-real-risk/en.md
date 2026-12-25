A bot set to risk 0.1% per trade can end up risking 0.42%. Nothing is broken: the exchange has a smallest order, and a small account can ask for less than that. Period Trader v1.1.462 now trades the minimum in a live trial and shows you the risk you are really taking.[1] Here is the arithmetic, and what else changed in the last seven releases.

## Where the extra risk comes from

A **live trial** lets a promising research setup trade real money at a small size while its paper test continues. The default risk is 0.1% of the account per trade, and the trial stops and closes its position after losing 1% of the account.[8]

Take a hypothetical account of $100 and a stop 4% away from the entry:

1. Risking 0.1% means losing about $0.10 if the stop is hit.
2. With a 4% stop, that calls for an order of $2.50.
3. PeriodTrader Exchange takes nothing under $10.[1]

Until now, that order was not sent, so a trial like this could run without ever trading. Now it trades the smallest order the exchange accepts. The app leaves a 5% margin in case the price moves, so the order is about $10.50. A stop 4% away then costs about $0.42, or 0.42% of the account.[8]

The setting still says 0.1%. The trade risks about four times that.

## Same setting, different accounts

These hypothetical cases all use 0.1% risk and the default 1% trial limit. The figures come from the sizing function in v1.1.462. Fees and slippage are not included.[8]

| Account | Stop distance | Order the risk asks for | Order traded | Real risk |
|---|---|---|---|---|
| $1,000 | 4% | $25.00 | $25.00 | 0.10% |
| $250 | 4% | $6.25 | about $10.50 | 0.17% |
| $100 | 2% | $5.00 | about $10.50 | 0.21% |
| $100 | 4% | $2.50 | about $10.50 | 0.42% |
| $50 | 4% | $1.25 | about $10.50 | 0.84% |
| $50 | 6% | $0.83 | none | would be 1.26% |

The smaller the account and the wider the stop, the further the real figure moves from the setting. The last row does not trade at all, because one stopped trade would lose more than the whole trial may lose.

There is a second reason a trial can refuse. A bot uses at most 25% of the account per position, so a $10.50 order needs about $42 in the account.[8]

> The trial's total limit does not grow with the order. At 0.1% per trade, ten full stops reach a 1% limit. At 0.42%, the third one goes past it.

That matters when you judge the result. A trial that ends after three losses has told you very little about the strategy.

## What to check on the bot's card

- **Trades the minimum order:** the card shows the approximate order size and the real risk next to the percentage you chose. You also get a notice.
- **Trial cannot trade:** the smallest order breaks one of the two limits above, and the card says which.
- **Order not sent:** when a bot's order does not go out, the card now gives the reason.[1]

If the real risk is more than you want, you do not have to start the trial. If it is already running, stopping it from the card also closes its open position. Remember that the figure assumes the stop fills at its price. Fees come on top, and a fast market can fill it worse.

## More leverage does not shrink the risk

Leverage now sits beside risk when you create a bot, with that market's own maximum. If you type a higher number, the form lowers it to the limit, and the AI chat refuses it.[1]

It is tempting to see leverage as the way around a small account. It is not. Leverage changes how much margin is set aside and how close liquidation is. It does not change the size of the trade, and it does not lower the exchange's $10 minimum.

## A demo account with 10,000 virtual dollars

Every login now includes a demo account that follows real market prices. You will find it under **Brokers & exchanges**, already connected, and it is the same account on your PC and your phone. You can pick it for a chart trade, a new research bot or a deployment. It is always marked Demo and never sends an order to an exchange.[2]

You can reset it to $10,000 up to five times a day. Stop its bots and close their demo trades first. The reset removes open demo positions and orders, on the phone too.[2][8]

One caution follows from the table above. On $10,000, a 0.1% risk with a 4% stop asks for a $250 order, so the $10 minimum never gets in the way. On a real $100 account it does. If you plan to trade small, practice with the order sizes you would really use, or the demo will hide this problem from you.

## Other changes worth knowing

- **Stops and targets, checked:** open bot trades show whether their stop and target are confirmed at the broker or exchange, and you get a notice if that changes. The check only reads. It never places or changes an order.[6]
- **The steadiness check works on PeriodTrader Exchange:** this test re-runs a setup with slightly different settings, and a setup must pass it before a live trial. It used to show "unavailable" on every bot there. Those bots are checked again by themselves.[3][8]
- **Paper tests keep their place:** one you start by hand on a setup that lost on similar markets is no longer stopped minutes later. It runs until it passes or fails on its own trades.[4]
- **Hyperliquid is paused:** you cannot connect it or use it for new bots, deployments or manual orders for now. Accounts already connected still show, and you can close positions and change stops and targets.[4]
- **Decision AI is gone:** its checks, advice and settings were removed. If you relied on it, review the risk settings on your bots.[1]
- **A new AI chat:** it shows its steps as it works, puts backtest results in a card with the balance curve, and offers two levels, Low and Medium, at about the same cost per question.[1][2]
- **Smaller fixes:** you can update from the sign-in screen, strategies submitted for translation now arrive, and a short exchange outage during research skips one test instead of filing an error report.[5][7]

## Sources

- [1] [Period Trader v1.1.462](https://github.com/Nesmill/period-trader/releases/tag/v1.1.462)
- [2] [Period Trader v1.1.461](https://github.com/Nesmill/period-trader/releases/tag/v1.1.461)
- [3] [Period Trader v1.1.460](https://github.com/Nesmill/period-trader/releases/tag/v1.1.460)
- [4] [Period Trader v1.1.459](https://github.com/Nesmill/period-trader/releases/tag/v1.1.459)
- [5] [Period Trader v1.1.458](https://github.com/Nesmill/period-trader/releases/tag/v1.1.458)
- [6] [Period Trader v1.1.457](https://github.com/Nesmill/period-trader/releases/tag/v1.1.457)
- [7] [Period Trader v1.1.456](https://github.com/Nesmill/period-trader/releases/tag/v1.1.456)
- [8] Sizing rules, limits and defaults read directly in the app, version 1.1.462.
