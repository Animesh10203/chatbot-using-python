"""
Web Interface for Customer Support Chatbot
Run: python web_app.py
Then open: http://localhost:5000
"""

import json
import datetime
import random
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from chatbot_core import CustomerSupportBot

# Global bot instance
bot = CustomerSupportBot()

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Customer Support Chatbot</title>
  <link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet"/>
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --bg: #0d1117;
      --surface: #161b22;
      --surface2: #21262d;
      --border: #30363d;
      --green: #3fb950;
      --green-dim: #238636;
      --green-glow: rgba(63, 185, 80, 0.15);
      --text: #e6edf3;
      --text-muted: #8b949e;
      --user-bubble: #1f6feb;
      --bot-bubble: #21262d;
      --radius: 16px;
    }

    body {
      font-family: 'Sora', sans-serif;
      background: var(--bg);
      color: var(--text);
      height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }

    .wrapper {
      width: 100%;
      max-width: 760px;
      height: 96vh;
      display: flex;
      flex-direction: column;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow: hidden;
      background: var(--surface);
      box-shadow: 0 0 60px rgba(0,0,0,0.6), 0 0 120px rgba(63,185,80,0.05);
    }

    /* Header */
    .header {
      background: var(--surface2);
      border-bottom: 1px solid var(--border);
      padding: 16px 24px;
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .avatar {
      width: 42px; height: 42px;
      border-radius: 50%;
      background: linear-gradient(135deg, #238636, #3fb950);
      display: flex; align-items: center; justify-content: center;
      font-size: 20px;
      flex-shrink: 0;
      box-shadow: 0 0 12px rgba(63,185,80,0.4);
    }

    .header-info h2 {
      font-size: 15px; font-weight: 600; color: var(--text);
    }
    .header-info p {
      font-size: 12px; color: var(--green); display: flex; align-items: center; gap: 5px;
    }
    .header-info p::before {
      content: '';
      width: 7px; height: 7px;
      border-radius: 50%;
      background: var(--green);
      display: inline-block;
      animation: pulse 2s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.5; transform: scale(0.8); }
    }

    .header-actions { margin-left: auto; display: flex; gap: 8px; }
    .btn-icon {
      background: none; border: 1px solid var(--border);
      color: var(--text-muted); border-radius: 8px;
      padding: 6px 10px; cursor: pointer; font-size: 13px;
      transition: all 0.2s;
    }
    .btn-icon:hover { border-color: var(--green); color: var(--green); }

    /* Messages */
    #chat-box {
      flex: 1;
      overflow-y: auto;
      padding: 24px 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      scrollbar-width: thin;
      scrollbar-color: var(--border) transparent;
    }
    #chat-box::-webkit-scrollbar { width: 4px; }
    #chat-box::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }

    .msg-row {
      display: flex;
      gap: 10px;
      align-items: flex-end;
      animation: fadeUp 0.3s ease;
    }
    @keyframes fadeUp {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .msg-row.user { flex-direction: row-reverse; }

    .msg-avatar {
      width: 30px; height: 30px;
      border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      font-size: 14px; flex-shrink: 0;
    }
    .bot .msg-avatar { background: linear-gradient(135deg, #238636, #3fb950); }
    .user .msg-avatar { background: var(--user-bubble); }

    .bubble {
      max-width: 72%;
      padding: 12px 16px;
      border-radius: 14px;
      font-size: 14px;
      line-height: 1.6;
    }
    .bot .bubble {
      background: var(--bot-bubble);
      border: 1px solid var(--border);
      border-bottom-left-radius: 4px;
      color: var(--text);
    }
    .user .bubble {
      background: var(--user-bubble);
      border-bottom-right-radius: 4px;
      color: #fff;
    }

    .timestamp {
      font-size: 10px;
      color: var(--text-muted);
      margin-top: 4px;
      font-family: 'JetBrains Mono', monospace;
    }
    .msg-row.user .timestamp { text-align: right; }

    /* Typing */
    .typing-indicator .bubble {
      display: flex; gap: 4px; padding: 14px 16px; align-items: center;
    }
    .dot {
      width: 7px; height: 7px; border-radius: 50%;
      background: var(--green);
      animation: bounce 1.2s infinite;
    }
    .dot:nth-child(2) { animation-delay: 0.2s; }
    .dot:nth-child(3) { animation-delay: 0.4s; }
    @keyframes bounce {
      0%, 80%, 100% { transform: translateY(0); opacity: 0.4; }
      40% { transform: translateY(-6px); opacity: 1; }
    }

    /* Suggestions */
    .suggestions {
      padding: 0 20px 12px;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }
    .suggestion-chip {
      background: none;
      border: 1px solid var(--border);
      color: var(--text-muted);
      padding: 6px 12px;
      border-radius: 20px;
      font-size: 12px;
      font-family: 'Sora', sans-serif;
      cursor: pointer;
      transition: all 0.2s;
    }
    .suggestion-chip:hover {
      border-color: var(--green);
      color: var(--green);
      background: var(--green-glow);
    }

    /* Input */
    .input-area {
      border-top: 1px solid var(--border);
      padding: 16px 20px;
      display: flex;
      gap: 10px;
      background: var(--surface2);
      align-items: center;
    }

    #user-input {
      flex: 1;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 16px;
      font-size: 14px;
      font-family: 'Sora', sans-serif;
      color: var(--text);
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
      resize: none;
      max-height: 100px;
    }
    #user-input::placeholder { color: var(--text-muted); }
    #user-input:focus {
      border-color: var(--green);
      box-shadow: 0 0 0 3px var(--green-glow);
    }

    #send-btn {
      width: 44px; height: 44px;
      border-radius: 12px;
      background: linear-gradient(135deg, #238636, #3fb950);
      border: none;
      cursor: pointer;
      display: flex; align-items: center; justify-content: center;
      flex-shrink: 0;
      transition: opacity 0.2s, transform 0.1s;
      font-size: 18px;
      color: white;
    }
    #send-btn:hover { opacity: 0.9; transform: scale(1.05); }
    #send-btn:active { transform: scale(0.95); }

    /* Scrollbar for Firefox */
    * { scrollbar-width: thin; scrollbar-color: #30363d transparent; }
  </style>
</head>
<body>
<div class="wrapper">
  <div class="header">
    <div class="avatar">🤖</div>
    <div class="header-info">
      <h2>Support Assistant</h2>
      <p>Online — Ready to help</p>
    </div>
    <div class="header-actions">
      <button class="btn-icon" onclick="clearChat()">🗑 Clear</button>
      <button class="btn-icon" onclick="downloadHistory()">💾 Export</button>
    </div>
  </div>

  <div id="chat-box"></div>

  <div class="suggestions" id="suggestions">
    <button class="suggestion-chip" onclick="sendSuggestion('Track my order')">📦 Track order</button>
    <button class="suggestion-chip" onclick="sendSuggestion('I need a refund')">💳 Refund</button>
    <button class="suggestion-chip" onclick="sendSuggestion('Technical problem')">🔧 Tech support</button>
    <button class="suggestion-chip" onclick="sendSuggestion('Reset my password')">🔑 Password reset</button>
    <button class="suggestion-chip" onclick="sendSuggestion('Create a support ticket')">🎫 Create ticket</button>
    <button class="suggestion-chip" onclick="sendSuggestion('Contact human agent')">📞 Talk to agent</button>
  </div>

  <div class="input-area">
    <textarea id="user-input" rows="1" placeholder="Type your message..." onkeydown="handleKey(event)"></textarea>
    <button id="send-btn" onclick="sendMessage()">➤</button>
  </div>
</div>

<script>
  const chatBox = document.getElementById('chat-box');
  let history = [];

  function getTime() {
    return new Date().toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'});
  }

  function appendMessage(role, text, time) {
    const row = document.createElement('div');
    row.className = `msg-row ${role}`;

    const icon = role === 'bot' ? '🤖' : '👤';
    const ts = time || getTime();

    row.innerHTML = `
      <div class="msg-avatar">${icon}</div>
      <div>
        <div class="bubble">${text}</div>
        <div class="timestamp">${ts}</div>
      </div>
    `;
    chatBox.appendChild(row);
    chatBox.scrollTop = chatBox.scrollHeight;
  }

  function showTyping() {
    const row = document.createElement('div');
    row.className = 'msg-row bot typing-indicator';
    row.id = 'typing';
    row.innerHTML = `
      <div class="msg-avatar">🤖</div>
      <div class="bubble">
        <span class="dot"></span><span class="dot"></span><span class="dot"></span>
      </div>
    `;
    chatBox.appendChild(row);
    chatBox.scrollTop = chatBox.scrollHeight;
  }

  function removeTyping() {
    const t = document.getElementById('typing');
    if (t) t.remove();
  }

  async function sendMessage() {
    const input = document.getElementById('user-input');
    const text = input.value.trim();
    if (!text) return;

    appendMessage('user', text);
    history.push({role: 'user', message: text, time: getTime()});
    input.value = '';
    input.style.height = 'auto';

    showTyping();

    try {
      const res = await fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: text})
      });
      const data = await res.json();
      removeTyping();
      appendMessage('bot', data.response);
      history.push({role: 'bot', message: data.response, time: getTime()});
    } catch(e) {
      removeTyping();
      appendMessage('bot', "⚠️ Connection error. Please try again.");
    }
  }

  function sendSuggestion(text) {
    document.getElementById('user-input').value = text;
    sendMessage();
  }

  function handleKey(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
    // Auto-resize textarea
    this.style.height = 'auto';
    this.style.height = this.scrollHeight + 'px';
  }

  async function clearChat() {
    await fetch('/clear', {method: 'POST'});
    chatBox.innerHTML = '';
    history = [];
    appendMessage('bot', 'Conversation cleared. How can I help you today? 🌟');
  }

  function downloadHistory() {
    const data = JSON.stringify(history, null, 2);
    const blob = new Blob([data], {type: 'application/json'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'chat_history.json';
    a.click();
  }

  // Initial greeting
  window.onload = () => {
    appendMessage('bot', "👋 Hello! Welcome to Customer Support. I'm here to help you with orders, billing, technical issues, and more. How can I assist you today?");
  };
</script>
</body>
</html>"""


class ChatHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Suppress default logging

    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode())

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        if self.path == "/chat":
            data = json.loads(body)
            user_message = data.get("message", "")
            response = bot.get_response(user_message)
            self.send_json({"response": response})

        elif self.path == "/clear":
            bot.clear_history()
            self.send_json({"status": "cleared"})


def run(port=5000):
    server = HTTPServer(("localhost", port), ChatHandler)
    print(f"\n{'='*50}")
    print(f"  🤖  Chatbot Web Interface Running")
    print(f"  🌐  Open: http://localhost:{port}")
    print(f"  Press Ctrl+C to stop")
    print(f"{'='*50}\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n✅ Server stopped.")


if __name__ == "__main__":
    run()
