import requests
import os

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(msg):

    requests.post(
        f"https://api.telegram.org/bot9161008425:AAFfGgqWyssVvj4EMU35RBmo11pmvwkBD_k/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": msg
        }
    )