import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@BETOFTHRONES"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

requests.post(url, data={
    "chat_id": CHANNEL,
    "text": "🔥 BET OF THRONES\n\nWelcome to our channel! ⚔️"
})
