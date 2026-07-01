import os
import re
import requests
from bs4 import BeautifulSoup

URL = "https://immi.homeaffairs.gov.au/what-we-do/whm-program/status-of-country-caps"

TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def telegram(message):
    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "HTML",
        },
        timeout=30,
    )

    print("Status Code:", response.status_code)
    print("Respuesta Telegram:")
    print(response.text)

    response.raise_for_status()


response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30,
)

response.raise_for_status()

text = BeautifulSoup(response.text, "html.parser").get_text(" ", strip=True)
text = re.sub(r"\s+", " ", text)

match = re.search(r"Spain\s+(Open|Closed|Paused)", text, re.IGNORECASE)

if not match:
    raise Exception("No se encontró el estado de España")

status = match.group(1).upper()

print("Estado detectado:", status)
print("Enviando mensaje de prueba a Telegram...")

# PRUEBA TEMPORAL
telegram(
    f"🧪 Prueba del monitor\n\n"
    f"Estado detectado para España: {status}\n\n"
    f"Si recibes este mensaje, el bot está correctamente configurado."
)