import yfinance as yf

ticker = yf.Ticker("AAPL")
df = ticker.history(period = "6mo")

df = df[["Close"]]
df["Next_close"] = df["Close"].shift(-1)
df["Target"] = (df["Next_close"] > df["Close"]).astype(int)
df = df.dropna()

print(df.head(10))