from fastapi import FastAPI

from app.strategy import analyze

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

    results = []

    for symbol in symbols:

        results.append(
            analyze(symbol)
        )

    return results