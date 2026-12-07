import os
import sys
import requests

TOKEN = os.environ["RUBIKA_TOKEN"]
CHAT_ID = "c0ELu7D0f2f7a59a71dfef85bb36630c"

base = "https://botapi.rubika.ir/v3/" + TOKEN

def send_photo(filename, caption):
    r = requests.post(
        base + "/requestSendFile",
        json={"type": "Image"}
    )
    r.raise_for_status()
    upload_url = r.json()["data"]["upload_url"]

    with open(filename, "rb") as f:
        r = requests.post(
            upload_url,
            files={"file": (filename, f, "image/jpeg")}
        )
    r.raise_for_status()
    file_id = r.json()["data"]["file_id"]

    r = requests.post(
        base + "/sendFile",
        json={
            "chat_id": CHAT_ID,
            "file_id": file_id,
            "type": "Image",
            "text": caption
        }
    )
    print(r.text)
    r.raise_for_status()

if sys.argv[1] == "morning":
    send_photo("sobh.jpg.jpg", "صبح بخیر 🌅")
elif sys.argv[1] == "night":
    send_photo("sobh.jpg (2).jpg", "شب بخیر 🌙")
