"""
Rule-Based AI Chatbot
---------------------
A simple chatbot that uses predefined rules (if-else logic)
to respond to user inputs.

Features:
- Handles greetings and exit commands
- Uses normalized input (case-insensitive, trimmed)
- Runs in a continuous loop
- Provides fallback responses for unknown inputs
"""

import random
import string


class ChatBot:
    def __init__(self):
        """Initialize chatbot rules and responses."""

        # Define input categories
        self.greetings = ["hi", "hello", "hey", "good morning", "good afternoon"]
        self.farewells = ["bye", "exit", "quit", "goodbye"]

        # Response variations (improves user experience)
        self.greeting_responses = [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Need any assistance?"
        ]

        self.farewell_responses = [
            "Goodbye!",
            "See you later!",
            "Thanks for chatting. Bye!"
        ]

        self.default_responses = [
            "I'm not sure I understand that.",
            "Could you rephrase that?",
            "I don't have a response for that yet."
        ]

    def normalize_input(self, user_input):
        """
        Normalize user input by:
        - Lowercasing
        - Removing punctuation
        - Stripping whitespace
        """
        user_input = user_input.lower().strip()

        # Remove punctuation
        user_input = user_input.translate(
            str.maketrans("", "", string.punctuation)
        )

        return user_input

    def get_response(self, user_input):
        """
        Determine chatbot response using rule-based logic (if-else).
        """

        # Greetings
        if user_input in self.greetings:
            return random.choice(self.greeting_responses)

        # Farewells
        elif user_input in self.farewells:
            return random.choice(self.farewell_responses)

        # Specific known questions
        elif user_input == "how are you":
            return "I'm just a program, but I'm running smoothly!"

        elif user_input == "what is your name":
            return "I'm a simple rule-based chatbot."

        # Keyword-based matching (slightly more flexible)
        elif "help" in user_input:
            return "I can respond to greetings, basic questions, and exit commands."

        # Fallback
        else:
            return random.choice(self.default_responses)

    def should_exit(self, user_input):
        """Check if the user wants to exit."""
        return user_input in self.farewells


def run_chatbot():
    """Main loop to run the chatbot."""

    bot = ChatBot()

    print("ChatBot: Hello! Type 'exit', 'bye', or 'quit' to end the chat.")

    while True:
        user_input = input("You: ")

        # Normalize input
        normalized_input = bot.normalize_input(user_input)

        # Check exit condition first
        if bot.should_exit(normalized_input):
            print(f"ChatBot: {random.choice(bot.farewell_responses)}")
            break

        # Get and print response
        response = bot.get_response(normalized_input)
        print(f"ChatBot: {response}")


# Entry point
if __name__ == "__main__":
    run_chatbot()