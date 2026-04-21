# 🤖 Customer Support Chatbot (Python)

A fully functional Python-based customer support chatbot with:
- **CLI mode** — run in your terminal
- **Web UI mode** — modern dark-themed browser interface

No external dependencies required — runs on Python 3.6+ standard library only!

---

## 🚀 Quick Start

### Option 1: Terminal / CLI Mode
```bash
python chatbot.py
```

### Option 2: Web Interface (Recommended)
```bash
python web_app.py
```
Then open your browser at: **http://localhost:5000**

---

## 📁 Project Structure

```
chatbot_project/
├── chatbot.py          # CLI entry point
├── chatbot_core.py     # Core bot logic (intent matching, history, etc.)
├── responses.py        # Intent keywords and response database
├── web_app.py          # Built-in HTTP server with web UI
├── requirements.txt    # Dependencies (none required!)
└── README.md           # This file
```

---

## 💬 Supported Topics

| Topic | Example Phrases |
|-------|----------------|
| 📦 Order Tracking | "Where is my order?", "Track package" |
| 💳 Billing | "I was overcharged", "Invoice help" |
| 🔄 Refunds | "I need a refund", "Money back" |
| 🔑 Password Reset | "Forgot password", "Can't login" |
| 🔧 Technical Support | "App not working", "Error message" |
| 📬 Returns & Exchanges | "Return item", "Exchange product" |
| 🚚 Shipping | "Delivery time", "When will it arrive" |
| 🎫 Support Tickets | "Create ticket", "Log an issue" |
| ❌ Cancel Order | "Cancel my order" |
| 📞 Contact Agent | "Talk to human", "Phone number" |
| 🏷 Promo Codes | "Discount code", "Voucher" |
| 😤 Complaints | "Frustrated", "Bad experience" |

---

## 🖥 CLI Commands

| Command | Action |
|---------|--------|
| `help` | Show available topics |
| `history` | View conversation history |
| `clear` | Start a new conversation |
| `quit` / `exit` | End the session |

---

## 🌐 Web Interface Features

- Real-time typing indicator
- Quick-reply suggestion chips
- Chat history export (JSON)
- Clear conversation button
- Mobile responsive design

---

## 🔧 Customization

### Add new intents
Edit `responses.py` — add a new key to the `RESPONSES` dict:

```python
"warranty": {
    "keywords": ["warranty", "guarantee", "covered"],
    "responses": [
        "Our products come with a 1-year warranty. Would you like to file a claim?",
    ]
}
```

### Change port (web mode)
```bash
# Edit web_app.py last line:
run(port=8080)
```

---

## 📋 Requirements

- Python 3.6+
- No external packages needed!

---

Made with ❤️ in Python
