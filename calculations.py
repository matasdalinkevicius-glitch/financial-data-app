import pandas as pd

TRADING_DAYS = 252

def daily_returns(prices):
    return prices.pct_change().dropna()

def yearly_volatility(prices):
    returns = daily_returns(prices)
    return returns.std() * TRADING_DAYS**0.5

def worst_drop(prices):
    peak = prices.cummax()
    drop = (prices - peak) / peak 
    return drop.min()

def yearly_growth(prices):
    years = (len(prices) - 1) / TRADING_DAYS
    total = prices.iloc[-1] / prices.iloc[0]
    return total**(1/years) - 1

def sharpe_ratio(prices, risk_free=0.02):
    average = daily_returns(prices).mean() * TRADING_DAYS
    return (average - risk_free) / yearly_volatility(prices)

def correlations(prices):
    returns = daily_returns(prices)
    return returns.corr()

def portfolio_value(prices, holdings):
    shares = pd.Series(holdings)
    owned = prices[shares.index]
    values = shares * owned
    return values.sum(axis=1)

def portfolio_weights(prices, holdings):
    shares = pd.Series(holdings)
    latest = prices[shares.index].iloc[-1]
    values = latest * shares
    return values / values.sum()


if __name__ == "__main__":
    from generator import generate_prices

    table = generate_prices()
    # print(daily_returns(table).shape)
    # print(yearly_volatility(table).round(3))
    # test = pd.Series([100, 80, 120, 90, 150, 105, 130])
    # print(worst_drop(test))
    # print(worst_drop(table).round(3))
    # print(correlations(table).round(2))
    small = pd.DataFrame({"Stock A": [100, 110, 99], "Stock B": [50, 50, 60]})
    # print(portfolio_value(small, {"Stock A": 3, "Stock B": 10}))

    a_and_d = portfolio_value(table, {"Stock A": 10, "Stock D": 10})
    a_and_e = portfolio_value(table, {"Stock A": 10, "Stock E": 10})
    print("A and D:", yearly_volatility(a_and_d).round(3), worst_drop(a_and_d).round(3))
    print("A and E:", yearly_volatility(a_and_e).round(3), worst_drop(a_and_e).round(3))
    weights = portfolio_weights(small, {"Stock A": 3, "Stock B": 10})
    print(weights.round(3))
    print("Biggest holding:", weights.idxmax(), weights.max().round(3))
    two_years = pd.Series([100] * 504 + [121])
    print(yearly_growth(two_years).round(3))
    print(yearly_growth(table).round(3))
    print(sharpe_ratio(table).round(2))