import numpy as np
import pandas as pd

assets={
"Stock A":{"yearly_growth":0.15, "yearly_volatility": 0.33, "market_weight": 0.8},
"Stock B":{"yearly_growth":0.07, "yearly_volatility": 0.15, "market_weight": 0.9},
"Stock C":{"yearly_growth":-0.1, "yearly_volatility": 0.42, "market_weight": 0.45},
"Stock D":{"yearly_growth":0.01, "yearly_volatility": 0.27, "market_weight": 0.68},
"Stock E":{"yearly_growth":-0.03, "yearly_volatility": 0.22, "market_weight": 0},
"Fund A":{"yearly_growth":0.02, "yearly_volatility": 0.1, "market_weight": 0.25},
"Fund B":{"yearly_growth":0.009, "yearly_volatility": 0.05, "market_weight": 0.86},
"Fund C":{"yearly_growth":-0.01, "yearly_volatility": 0.065, "market_weight": 0.91},
}

TRADING_DAYS = 252
DAYS = 3 * TRADING_DAYS

CRASH_START = 400
CRASH_DAYS = 20
CRASH_PUSH = 1

rng = np.random.default_rng(42)
all_prices = {}
all_returns={}
market=rng.standard_normal(DAYS)
crash_end= CRASH_START + CRASH_DAYS
market[CRASH_START:crash_end] -= CRASH_PUSH

for name in assets:
    settings = assets[name]

    daily_growth = settings["yearly_growth"] / TRADING_DAYS
    daily_volatility = settings["yearly_volatility"] / (TRADING_DAYS**0.5)

    weight = settings["market_weight"]
    own = rng.standard_normal(DAYS)
    draws = weight * market + (1 - weight**2)**0.5 * own

    returns = daily_growth + daily_volatility * draws
    prices = 100 * np.cumprod(1 + returns)

    all_prices[name] = prices
    all_returns[name]= returns

    measured_volatility = returns.std() * TRADING_DAYS**0.5
    print(name, round(measured_volatility, 3), round(prices[-1], 2))
    crash_fall = prices[crash_end - 1] / prices[CRASH_START - 1] - 1
    print("   crash:", round(crash_fall * 100, 1), "%")
    
print(np.corrcoef(all_returns["Stock A"], all_returns["Stock B"])[0, 1])
print(np.corrcoef(all_returns["Stock A"], all_returns["Stock E"])[0, 1])

dates = pd.bdate_range(start="2023-01-02", periods=DAYS)
table = pd.DataFrame(all_prices, index=dates)                    # which dictionary holds the prices?

print(table.shape)
print(table.head(3).round(2))
print(table.tail(2).round(2))