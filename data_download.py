import yfinance as yf

stock = "AAPL"   # Apple stock

df = yf.download(stock, start="2020-01-01", end="2026-01-01")

df.to_csv("data.csv")

print("Download complete")