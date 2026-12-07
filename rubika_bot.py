import os
import requests

TOKEN = os.environ["RUBIKA_TOKEN"]
CHAT_ID = "c0ELu7D0f2f7a59a71dfef85bb36630c"

base = "https://botapi.rubika.ir/v3/" + TOKEN

def send_photo(path, caption):
    r = requests.post(
        base + "/requestSendFile",
        json={"type": "Image"}
    )
    upload_url = r.json()["data"]["upload_url"]

    with open(path, "rb") as f:
        r = requests.post(
            upload_url,
            files={"file": (os.path.basename(path), f, "image/jpeg")}
        )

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

send_photo("sobh.jpg", "صبح بخیر 🌅")
