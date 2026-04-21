"""
Customer Support Chatbot - Main Entry Point
Run: python chatbot.py
"""

import os
import json
import datetime
from chatbot_core import CustomerSupportBot


def main():
    print("\n" + "=" * 60)
    print("  🤖  Customer Support Chatbot")
    print("=" * 60)
    print("  Type 'quit' or 'exit' to end the conversation")
    print("  Type 'history' to view chat history")
    print("  Type 'clear' to start a new conversation")
    print("  Type 'help' for available commands")
    print("=" * 60 + "\n")

    bot = CustomerSupportBot()

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exit"):
                print("\nBot: Thank you for contacting support. Have a great day! 👋\n")
                break

            if user_input.lower() == "history":
                bot.display_history()
                continue

            if user_input.lower() == "clear":
                bot.clear_history()
                print("Bot: Conversation cleared. How can I help you today?\n")
                continue

            if user_input.lower() == "help":
                bot.show_help()
                continue

            response = bot.get_response(user_input)
            print(f"\nBot: {response}\n")

        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! Have a great day! 👋\n")
            break


if __name__ == "__main__":
    main()
