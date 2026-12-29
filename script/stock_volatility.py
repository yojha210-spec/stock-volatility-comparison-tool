import yfinance as yf
import math as ma
import matplotlib.pyplot as pl

DAYS_PER_YEAR = 247

def get_returns(ticker):
    price = yf.Ticker(ticker).history(period="1y")
    if price.empty:
        print("No data found for", ticker)
        return None
    return price["Close"].pct_change() * 100

def compare_volatility(symbol):
    tickers = {symbol: symbol + ".NS", "Nifty 50": "^NSEI", "Sensex": "^BSESN"}
    pl.figure(figsize=(10, 4))

    for name, ticker in tickers.items():
        returns = get_returns(ticker)
        if returns is None:
            continue
        annual_vol = returns.std() * ma.sqrt(DAYS_PER_YEAR)
        print(name, "annual volatility:", round(annual_vol, 2), "%")

        rolling_vol = returns.rolling(21).std() * ma.sqrt(DAYS_PER_YEAR)
        pl.plot(rolling_vol.index, rolling_vol, label=name)

    pl.title("21-day rolling volatility (annualised)")
    pl.xlabel("Date")
    pl.ylabel("Volatility (%)")
    pl.legend()
    pl.show()
