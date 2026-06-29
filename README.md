# WhatsApp Bulk Sender 📨

Send personalised or bulk WhatsApp messages to hundreds of contacts automatically via WhatsApp Web. No API needed, no monthly fees.

---

## Features
- Send same message to all contacts
- Send personalised messages per contact (Hi [Name]!)
- Load contacts from Excel file
- Saves WhatsApp Web session (scan QR only once)
- Smart random delays to avoid bans
- Full send log with timestamps
- Skips invalid/empty numbers automatically

---

## Setup

### 1. Install dependencies
```
pip install selenium pandas openpyxl
```

### 2. Install ChromeDriver
- Download from: https://chromedriver.chromium.org/downloads
- Match your Chrome browser version
- Place chromedriver.exe in the same folder as sender.py

### 3. Prepare your contacts.xlsx
| phone | name | message |
|-------|------|---------|
| 919876543210 | Rahul | Hi Rahul! 20% off today! |
| 919823456789 | Priya | |

- **phone**: Include country code (91 for India), no + or spaces
- **name**: Contact name for personalisation
- **message**: Leave empty to use the default SAME_MESSAGE

Run `python contacts_sample.xlsx.py` to generate a sample file.

### 4. Configure sender.py
```python
SAME_MESSAGE = "Your default message here"
MESSAGE_MODE = "both"   # "same", "personal", or "both"
DELAY_MIN = 8           # Seconds between messages
DELAY_MAX = 15
```

### 5. Run
```
python sender.py
```

- Browser opens WhatsApp Web
- Scan QR code with your phone
- Once chats load, press ENTER in terminal
- Bot sends messages automatically

---

## Message Modes
| Mode | Behaviour |
|------|-----------|
| same | Sends SAME_MESSAGE to everyone |
| personal | Sends custom message from Excel, falls back to SAME_MESSAGE |
| both | Uses custom message if available, else SAME_MESSAGE |

---

## Safe Usage Tips
- Keep delays at 8-15 seconds minimum
- Send max 200-300 messages per session
- Don't send to numbers who haven't interacted with you
- Use on a number that has been active for 3+ months

---

## Requirements
- Python 3.8+
- Google Chrome browser
- ChromeDriver (matching Chrome version)
- Libraries: selenium, pandas, openpyxl
