import pywhatkit as kit
import pandas as pd
import time
from datetime import datetime, timedelta

LOG_FILE = "send_log.txt"

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def load_contacts():
    try:
        df = pd.read_excel("contacts.xlsx")
        df.columns = df.columns.str.lower().str.strip()
        log(f"Loaded {len(df)} contacts from contacts.xlsx")
        return df
    except Exception as e:
        print(f"ERROR: Could not load contacts.xlsx — {e}")
        raise

def get_user_inputs():
    print("\n" + "="*50)
    print("   WhatsApp Bulk Sender")
    print("="*50)

    print("\nChoose message mode:")
    print("  1) Send SAME message to everyone")
    print("  2) Send PERSONALISED messages from Excel")
    print("  3) Both (use Excel message if available, else default)")

    while True:
        mode_input = input("\nEnter choice (1/2/3): ").strip()
        if mode_input in ["1", "2", "3"]:
            mode = {"1": "same", "2": "personal", "3": "both"}[mode_input]
            break
        print("Please enter 1, 2, or 3.")

    default_message = ""
    if mode_input in ["1", "3"]:
        print("\nType your default message below (press ENTER twice when done):")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        default_message = "\n".join(lines)

    return mode, default_message

def build_message(row, mode, default_message):
    name = str(row.get("name", "")).strip()
    custom = str(row.get("message", "")).strip()

    if mode == "same":
        return default_message
    elif mode == "personal":
        if custom and custom.lower() != "nan":
            return custom.replace("[Name]", name).replace("[name]", name)
        elif name:
            return f"Hi {name}! {default_message}"
        else:
            return default_message
    elif mode == "both":
        if custom and custom.lower() != "nan":
            return custom.replace("[Name]", name).replace("[name]", name)
        else:
            return default_message

def send_messages():
    df = load_contacts()
    mode, default_message = get_user_inputs()

    print("\n" + "="*50)
    print("READY TO SEND")
    print(f"Contacts loaded : {len(df)}")
    print(f"Mode            : {mode}")
    if default_message:
        print(f"Default message : {default_message[:60]}...")
    print("="*50)
    print("\n>>> Open WhatsApp Web in your browser and make sure you are logged in.")
    print(">>> Do NOT touch your mouse or keyboard while sending.")
    input(">>> Press ENTER to start sending...\n")

    sent = 0
    failed = 0

    for index, row in df.iterrows():
        phone = str(row.get("phone", "")).strip().replace(" ", "").replace("-", "")
        if not phone.startswith("+"):
            phone = "+" + phone
        name = str(row.get("name", f"Contact {index+1}")).strip()

        if not phone or phone.lower() == "+nan":
            log(f"Skipping row {index+1} — no phone number.")
            continue

        message = build_message(row, mode, default_message)

        send_time = datetime.now() + timedelta(seconds=90)
        hour = send_time.hour
        minute = send_time.minute

        try:
            log(f"Sending to {name} ({phone})...")
            kit.sendwhatmsg(phone, message, hour, minute, wait_time=20, tab_close=True, close_time=5)
            sent += 1
            log(f"Done [{sent} sent / {failed} failed]")
            log(f"Waiting 100s before next contact...")
            time.sleep(100)

        except Exception as e:
            failed += 1
            log(f"Failed to send to {name} ({phone}): {e}")
            time.sleep(10)
            continue

    print("\n" + "="*50)
    log(f"ALL DONE! Sent: {sent} | Failed: {failed}")
    print("="*50)

if __name__ == "__main__":
    send_messages()