
import os
import json
import urllib.request

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@BETOFTHRONES"

message = """👑 BET OF THRONES

مرحباً بكم في عرش التوقعات!

⚽ تابعوا معنا:
• مباريات اليوم
• التحليلات والإحصائيات
• التوقعات الرياضية

🔥 THE GAME HAS BEGUN

⚠️ التوقعات احتمالية وليست ضماناً للربح. راهن بمسؤولية."""

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

data = json.dumps({
    "chat_id": CHANNEL,
    "text": message
}).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(request) as response:
    print(response.read().decode("utf-8"))
  
