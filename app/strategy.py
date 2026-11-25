import yfinance as yf


def analyze(symbol):
    hist = yf.Ticker(symbol).history(period="60d")

    if len(hist) < 20:
        return {
            "symbol": symbol,
            "signal": "NO DATA"
        }

    price = round(hist["Close"].iloc[-1], 2)

    ma20 = round(
        hist["Close"].rolling(20).mean().iloc[-1],
        2
    )

    bias = round(
        (price - ma20) / ma20 * 100,
        2
    )

    # 策略判斷
    if price < ma20 and bias <= -5:
        signal = "BUY"

    elif price > ma20 and bias >= 5:
        signal = "SELL"

    else:
        signal = "HOLD"

    return {
        "symbol": symbol,
        "price": price,
        "ma20": ma20,
        "bias": bias,
        "signal": signal,
    }
