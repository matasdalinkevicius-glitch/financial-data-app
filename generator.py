import numpy as np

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

TRADING_DAYS=252
settings=assets["Stock C"]

daily_growth= settings["yearly_growth"] / TRADING_DAYS
daily_volatility= settings["yearly_volatility"] / (TRADING_DAYS**0.5)

print(daily_growth)
print(daily_volatility)

rng = np.random.default_rng(42)
draw = rng.standard_normal()

day_return = daily_growth + daily_volatility * draw

print(draw)
print(day_return)