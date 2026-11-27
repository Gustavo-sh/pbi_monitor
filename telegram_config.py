import requests
import time
from dotenv import load_dotenv
import os

load_dotenv(r"C:\GitHub\pbi_monitor")

NOVO_TELEGRAM_BOT_TOKEN = os.getenv("NOVO_TELEGRAM_BOT_TOKEN")
NOVO_TELEGRAM_CHAT_ID = os.getenv("NOVO_TELEGRAM_CHAT_ID")

def notify_telegram(msg):
    url = f"https://api.telegram.org/bot{NOVO_TELEGRAM_BOT_TOKEN}/sendMessage"

    for tentativa in range(3):
        try:
            requests.post(
                url,
                json={
                    "chat_id": NOVO_TELEGRAM_CHAT_ID,
                    "text": msg
                },
                timeout=30
            )
            return

        except requests.exceptions.RequestException as e:

            if tentativa < 2:
                time.sleep(5)