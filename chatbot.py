import json
import os
from dotenv import load_dotenv

load_dotenv()

class ChatBot:

    def __init__(self):
        self.name = os.getenv("BOT_NAME", "ChatBot")
        self.history = []
        self.filename = "chat_history.json"
        self.load_history()

    def add_message(self, message):
        self.history.append({
            "user": message
        })

        self.save_history()

    def get_reply(self, message):
        message = message.lower()

        if "hello" in message or "hi" in message:
            reply = f"Hello! I am {self.name}."

        elif "name" in message:
            reply = f"My name is {self.name}."

        elif "how are you" in message:
            reply = "I am doing great! How can I help you?"

        elif "bye" in message:
            reply = "Goodbye! Have a nice day!"

        else:
            reply = "Sorry, I don't understand that."

        self.history.append({
            "bot": reply
        })

        self.save_history()

        return reply

    def save_history(self):
        with open(self.filename, "w") as file:
            json.dump(self.history, file, indent=4)

    def load_history(self):
        try:
            with open(self.filename, "r") as file:
                self.history = json.load(file)

        except FileNotFoundError:
            self.history = []
            print("No previous chat history found.")