
import os
import sys
import time
import requests

TOKEN = os.environ["RUBIKA_TOKEN"]
CHAT_ID = "c0ELu7D0f2f7a59a71dfef85bb36630c"

base = "https://botapi.rubika.ir/v3/" + TOKEN


def post_retry(url, **kwargs):
    for attempt in range(5):
        try:
            response = requests.post(
                url,
                timeout=(30, 120),
                **kwargs
            )
            response.raise_for_status()
            return response

        except requests.RequestException:
            if attempt == 4:
                raise

            print("Connection failed. Retrying...")
            time.sleep(10 * (attempt + 1))


def send_photo(filename, caption):
    r = post_retry(
        base + "/requestSendFile",
        json={"type": "Image"}
    )

    upload_url = r.json()["data"]["upload_url"]

    for attempt in range(5):
        try:
            with open(filename, "rb") as f:
                r = requests.post(
                    upload_url,
                    files={"file": (filename, f, "image/jpeg")},
                    timeout=(30, 120)
                )

            r.raise_for_status()
            file_id = r.json()["data"]["file_id"]
            break

        except requests.RequestException:
            if attempt == 4:
                raise

            print("Upload failed. Retrying...")
            time.sleep(10 * (attempt + 1))

    r = post_retry(
        base + "/sendFile",
        json={
            "chat_id": CHAT_ID,
            "file_id": file_id,
            "type": "Image",
            "text": caption
        }
    )

    print(r.text)


if sys.argv[1] == "morning":
    send_photo("sobh.jpg.jpg", "صبح بخیر 🌅")

elif sys.argv[1] == "night":
    send_photo("sobh.jpg (2).jpg", "شب بخیر 🌙")
