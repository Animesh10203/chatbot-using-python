"""
Customer Support Chatbot Core
Handles intent recognition, response generation, and conversation management.
"""

import re
import json
import datetime
import random
from responses import RESPONSES, FALLBACK_RESPONSES, GREETINGS


class CustomerSupportBot:
    def __init__(self):
        self.conversation_history = []
        self.session_start = datetime.datetime.now()
        self.user_name = None
        self.ticket_counter = 1000

    def get_response(self, user_input: str) -> str:
        """Process user input and return appropriate response."""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")

        # Store message in history
        self.conversation_history.append({
            "timestamp": timestamp,
            "role": "user",
            "message": user_input
        })

        # Generate response
        response = self._process_input(user_input.lower())

        # Store bot response in history
        self.conversation_history.append({
            "timestamp": timestamp,
            "role": "bot",
            "message": response
        })

        return response

    def _process_input(self, text: str) -> str:
        """Match user input to intents and return a response."""

        # Extract user name if provided
        name_match = re.search(r"(?:my name is|i am|i'm|call me)\s+([a-zA-Z]+)", text)
        if name_match:
            self.user_name = name_match.group(1).capitalize()
            return f"Nice to meet you, {self.user_name}! How can I assist you today?"

        # Check for greeting
        for keyword in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "howdy", "greetings"]:
            if keyword in text:
                greeting = random.choice(GREETINGS)
                if self.user_name:
                    greeting = greeting.replace("there", self.user_name)
                return greeting

        # Check intents in order of specificity
        for intent, data in RESPONSES.items():
            for keyword in data["keywords"]:
                if keyword in text:
                    response = random.choice(data["responses"])
                    # Handle ticket creation
                    if "{ticket_id}" in response:
                        self.ticket_counter += 1
                        response = response.replace("{ticket_id}", f"TKT-{self.ticket_counter}")
                    # Personalize if name is known
                    if self.user_name and "{name}" in response:
                        response = response.replace("{name}", self.user_name)
                    return response

        # Fallback response
        return random.choice(FALLBACK_RESPONSES)

    def display_history(self):
        """Display the conversation history."""
        if not self.conversation_history:
            print("\nBot: No conversation history yet.\n")
            return

        print("\n" + "=" * 60)
        print("  📜  Conversation History")
        print("=" * 60)
        for entry in self.conversation_history:
            role_label = "You" if entry["role"] == "user" else "Bot"
            print(f"[{entry['timestamp']}] {role_label}: {entry['message']}")
        print("=" * 60 + "\n")

    def clear_history(self):
        """Clear conversation history and reset session."""
        self.conversation_history = []
        self.session_start = datetime.datetime.now()
        self.user_name = None

    def show_help(self):
        """Display help information."""
        print("""
Bot: Here are some topics I can help you with:
  📦  Order tracking and status
  💳  Billing, payments, and refunds
  🔧  Technical support and troubleshooting
  🔑  Account and password issues
  📦  Returns and exchanges
  📞  Shipping and delivery
  🎫  Create a support ticket
  ℹ️   General product information

Just type your question naturally and I'll do my best to help!
""")

    def save_history(self, filename: str = "chat_history.json"):
        """Save conversation history to a JSON file."""
        data = {
            "session_start": self.session_start.isoformat(),
            "session_end": datetime.datetime.now().isoformat(),
            "user_name": self.user_name,
            "messages": self.conversation_history
        }
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        print(f"\nBot: Conversation saved to '{filename}'\n")
