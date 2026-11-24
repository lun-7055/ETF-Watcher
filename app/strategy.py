import yfinance as yf


def analyze(symbol):

    hist = yf.Ticker(symbol).history(period="60d")

    price = hist["Close"].iloc[-1]

    ma20 = hist["Close"].rolling(20).mean().iloc[-1]

    signal = (
        "BUY"
        if price > ma20
        else "SELL"
    )

    return {
        "symbol": symbol,
        "price": round(price, 2),
        "ma20": round(ma20, 2),
        "signal": signal
    }

