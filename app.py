import streamlit as st
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Industry Stock Dashboard", layout="wide")

st.title("📊 Stock Market Intelligence Dashboard (Industry Level)")
st.markdown("Advanced financial analytics with professional insights")

# ---------------- INPUT ----------------
colA, colB = st.columns(2)

with colA:
    stock1 = st.text_input("Enter Stock 1", "AAPL")

with colB:
    stock2 = st.text_input("Enter Stock 2", "TSLA")

# ---------------- DATA FUNCTION ----------------
@st.cache_data
def get_data(stock):
    df = yf.download(stock, start="2020-01-01", end="2026-01-01")

    if hasattr(df.columns, "levels"):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()
    df.columns = [str(c).strip() for c in df.columns]

    for col in ["Open", "High", "Low", "Close", "Volume"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna()

    df["Return"] = df["Close"].pct_change()
    df["MA20"] = df["Close"].rolling(20).mean()

    return df.dropna()

df1 = get_data(stock1)
df2 = get_data(stock2)

# ---------------- METRICS ----------------
st.subheader("📌 Key Metrics Comparison")

c1, c2 = st.columns(2)

with c1:
    st.metric(f"{stock1} Latest Price", round(df1["Close"].iloc[-1], 2))
    st.metric("Volatility", round(df1["Close"].std(), 2))

with c2:
    st.metric(f"{stock2} Latest Price", round(df2["Close"].iloc[-1], 2))
    st.metric("Volatility", round(df2["Close"].std(), 2))

# ---------------- PRICE TREND ----------------
st.subheader("📈 Price Comparison")

plt.figure(figsize=(12,5))
plt.plot(df1["Date"], df1["Close"], label=stock1)
plt.plot(df2["Date"], df2["Close"], label=stock2)
plt.legend()
plt.xticks(rotation=45)
st.pyplot(plt)

# ---------------- MOVING AVERAGE ----------------
st.subheader("📊 Moving Average Trend (Stock 1)")

plt.figure(figsize=(12,5))
plt.plot(df1["Date"], df1["Close"], label="Close")
plt.plot(df1["Date"], df1["MA20"], label="MA20")
plt.legend()
plt.xticks(rotation=45)
st.pyplot(plt)

# ---------------- RETURNS ----------------
st.subheader("📉 Returns Distribution")

plt.figure(figsize=(10,5))
sns.histplot(df1["Return"], bins=40, kde=True)
st.pyplot(plt)

# ---------------- VOLUME ----------------
st.subheader("🔊 Volume Analysis")

plt.figure(figsize=(12,5))
plt.plot(df1["Date"], df1["Volume"])
plt.xticks(rotation=45)
st.pyplot(plt)

# ---------------- INSIGHTS ----------------
st.subheader("🧠 AI-Style Insights")

insight = f"""
• {stock1} shows volatility of {round(df1['Close'].std(),2)}
• {stock2} shows volatility of {round(df2['Close'].std(),2)}

• Higher volatility = more risk but more trading opportunity
• Moving average indicates overall trend direction

Conclusion: {stock1 if df1['Close'].mean() > df2['Close'].mean() else stock2} shows stronger average performance.
"""

st.info(insight)

# ---------------- DOWNLOAD ----------------
st.download_button(
    "📥 Download Stock Data (CSV)",
    df1.to_csv(index=False),
    "stock_data.csv"
)

st.success("Dashboard Ready 🚀")