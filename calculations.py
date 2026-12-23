TRADING_DAYS = 252

def daily_returns(prices):
    return prices.pct_change().dropna()

def yearly_volatility(prices):
    returns = daily_returns(prices)
    return returns.std() * TRADING_DAYS**0.5

if __name__ == "__main__":
    from generator import generate_prices

    table = generate_prices()
    print(daily_returns(table).shape)
    print(yearly_volatility(table).round(3))