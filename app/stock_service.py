import yfinance as yf

def get_price(symbol):

    stock = yf.Ticker(symbol)

    price = stock.history(period="1d")["Close"].iloc[-1]

    return round(price, 2)