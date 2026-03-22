import requests
import sqlite3

TOKEN = "BOT_TOKEN"
CHAT_ID = "CHAT_ID"

def send(msg):
    requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                 params={"chat_id": CHAT_ID, "text": msg})

conn = sqlite3.connect("network.db")
cur = conn.cursor()

cur.execute("""
SELECT ip, SUM(gb) as total
FROM traffic
GROUP BY ip
HAVING total > 1
""")

for ip, total in cur.fetchall():
    send(f" {ip} a consommé {total:.2f} GB")
