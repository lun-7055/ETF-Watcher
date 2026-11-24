from fastapi import FastAPI
from app.strategy import analyze
from app.telegram import send_message

app = FastAPI()


@app.get("/")
def root():

    return {
        "message": "ETF Monitor Running"
    }


@app.get("/check")
def check():

    symbols = [
        "0050.TW",
        "0056.TW",
        "00878.TW",
        "00919.TW"
    ]


    TARGETS = {
    "0050.TW": 88,
    "0056.TW": 42,
    "00878.TW": 29,
    "00919.TW": 27.5
}
    results = []

    for symbol in symbols:

        
        data = analyze(symbol)
        target = TARGETS[symbol]
     # 警示條件
        if data["price"] >= target:
            send_message(
                f"🚨 {symbol} 達到目標價\n"
                f"目標：{target}\n"
                f"目前：{data['price']}"
            )
        results.append(data)
    return results

