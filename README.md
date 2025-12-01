# Telegram Complaint & Feedback Bot

Professional Telegram bot for beauty salons, tattoo studios, clinics, and service businesses.

Allows clients to easily submit complaints or feedback through a beautiful step-by-step form with buttons.  
All data (name, phone, studio, visit time, master, message) is instantly sent to the owner/admin in private messages.

Built with Aiogram 3.x — fast, clean, modern, and production-ready.

Fully functional | Easy to deploy | Clean code | Ready in 1 day

---
## Features

- Step-by-step form with intuitive UX/UI
- Inline buttons for studio selection
- Phone number validation
- "Cancel" button at any step
- Instant notification to admin with full client details
- Clean, structured, and maintainable Python code
- 24/7 ready (VPS, Ubuntu, Docker, etc.)
---

## Screenshots

<p align="center">
  <table>
    <tr>
      <td><img src="https://github.com/binaryw0rm/Telegram-Complaint-Feedback-Bot/blob/main/client_part_1.jpg?raw=true" width="250"></td>
      <td><img src="https://github.com/binaryw0rm/Telegram-Complaint-Feedback-Bot/blob/main/client_part_2.jpg?raw=true" width="250"></td>
      <td><img src="https://github.com/binaryw0rm/Telegram-Complaint-Feedback-Bot/blob/main/message_for_director.jpg?raw=true" width="250"></td>
    </tr>
  </table>
</p>

---

## Tech Stack

- Python 3.8+
- Aiogram 3.13+ (latest)
- FSM (Finite State Machine) for multi-step forms
- python-dotenv for config

---
## Project Structure

```
telegram-complaint-bot/
├── bot.py                     # Main entry point
├── config.py                  # Loads environment variables
├── .env                       # Your secrets (BOT_TOKEN, ADMIN_ID)
├── .env.example               # Template for .env
├── requirements.txt
├──
├── handlers/
│   ├── init.py
│   ├── start.py               # /start command & welcome message
│   └── complaint.py           # All form steps + admin notification
│
├── keyboards/
│   ├── init.py
│   └── inline.py              # Studio keyboard + Cancel button
│
└── states/
├── init.py
└── complaint.py           # FSM states (name → phone → studio → etc.)
```


---
## Installation & Launch (Ubuntu/Debian)

```
git clone https://github.com/yourusername/telegram-complaint-bot.git
cd telegram-complaint-bot

python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

cp .env.example .env
nano .env
```

### Configure .env

```
BOT_TOKEN=8122604993:AAHxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ADMIN_ID=123456789        # Your Telegram ID (@userinfobot to get it)
```

### Run 

```
python bot.py
```
Bot is running!
---

## Auto-start on server reboot (systemd)

```
sudo nano /etc/systemd/system/complaint-bot.service
```

```
[Unit]
Description=Telegram Complaint & Feedback Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/bot_2
Environment=PATH=/root/bot_2/venv/bin
ExecStart=/root/bot_2/venv/bin/python bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```
### Enable and start:

```
sudo systemctl daemon-reexec
sudo systemctl enable complaint-bot.service
sudo systemctl start complaint-bot.service
sudo systemctl status complaint-bot.service
```
## License

MIT License — free to use, modify, and sell.

## Author

Made with passion for freelancers and business owners
Contact: @binaryw0rm
---
If you like this project — star it on GitHub!
Helps me create more high-quality open-source bots

