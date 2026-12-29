# stock-volatility-comparison-tool
Python tool that compares an Indian stock's volatility with the Nifty 50 and Sensex

# Stock Volatility Comparison
Enter an NSE stock symbol to see how sharply its price has moved
over the past year, compared with the Nifty 50 and Sensex.

## What it does
- Downloads one year of daily prices from Yahoo Finance
- Calculates daily returns and annualised volatility
- Charts 21-day rolling volatility for the stock and both indices

## Built with
Python, yfinance, matplotlib

## How to run
1. Open the notebook in Google Colab
2. Run all cells
3. Enter a symbol, for example TCS

## Sample result
<img width="746" height="305" alt="image" src="https://github.com/user-attachments/assets/0a75877b-a327-408a-8d60-b4445be8b3c1" />
reliance vs nifty 50 vs sensex volatility on 29th of december 2026

## Limitations
Describes past price swings only. It is not a prediction or
investment advice. Volatility is annualised using 247 trading days.

## What I learned
[Two or three points in your own words]
