from fastapi import FastAPI
from app.strategy import analyze
from app.telegram import send_message

app = FastAPI()

symbols = [
    "0050.TW",
    "0056.TW",
    "00878.TW",
    "00919.TW"
]


@app.get("/check")
def check():

    results = []

    for symbol in symbols:

        result = analyze(symbol)
        results.append(result)

        if result["signal"] == "BUY":

            send_message(
                f"""
🟢 BUY SIGNAL

標的: {result['symbol']}
現價: {result['price']}

MA20: {result['ma20']}
乖離率: {result['bias']}%
"""
            )

        elif result["signal"] == "SELL":

            send_message(
                f"""
🔴 SELL SIGNAL

標的: {result['symbol']}
現價: {result['price']}

MA20: {result['ma20']}
乖離率: {result['bias']}%
"""
            )

    return results