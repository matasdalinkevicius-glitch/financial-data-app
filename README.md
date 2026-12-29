# Financial data app
This app takes your investment holdings and calculates the main risk measures of your portfolio.
All prices are made up.

## What it shows
- Portfolio value over time
- Yearly volatility
- Biggest drawdown
- How your money is split
- Correlations between your holdings

The prices come from `generator.py`, and the calculations are in `calculations.py`.

## How to run it
```
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

I built this while learning Python, using AI as a tutor and for the page layout.

[Try the app](https://matas-financial-app.streamlit.app)

