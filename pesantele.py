import requests
import time
import sys

LOG_FILE = "telegram_log.txt"


def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")


def validate_token(token):
    url = f"https://api.telegram.org/bot{token}/getMe"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()

        if r.status_code == 200 and data.get("ok"):
            print(f"\n✅ Token valid. Bot name: {data['result']['username']}")
            return True
        else:
            print("\n❌ Token tidak valid.")
            log(str(data))
            return False

    except requests.exceptions.RequestException as e:
        print("\n❌ Tidak bisa konek ke Telegram.")
        log(str(e))
        return False


def send_message(token, chat_id, message, retries=3):
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    for attempt in range(1, retries + 1):
        try:
            r = requests.post(url, data=payload, timeout=10)
            data = r.json()

            if r.status_code == 200 and data.get("ok"):
                print("\n✅ Pesan berhasil dikirim!")
                log("SUCCESS: Message sent")
                return True

            else:
                print(f"\n⚠️ Gagal (Attempt {attempt})")
                print(data)
                log(str(data))

        except requests.exceptions.RequestException as e:
            print(f"\n⚠️ Error koneksi (Attempt {attempt})")
            log(str(e))

        time.sleep(2)

    print("\n❌ Gagal total setelah beberapa percobaan.")
    return False


def main():
    print("=== TELEGRAM BOT SENDER PRO ===")

    token = input("Masukkan TOKEN bot: ").strip()

    if not validate_token(token):
        sys.exit()

    chat_id = input("Masukkan CHAT ID / @username: ").strip()

    if not chat_id:
        print("❌ Chat ID tidak boleh kosong.")
        return

    message = input("Masukkan pesan: ").strip()

    if not message:
        print("❌ Pesan tidak boleh kosong.")
        return

    send_message(token, chat_id, message)


if __name__ == "__main__":
    main()
