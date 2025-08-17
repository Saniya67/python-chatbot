import os
import json
import random

# Always load intents.json from the same folder as this script
base_dir = os.path.dirname(os.path.abspath(__file__))
intents_file = os.path.join(base_dir, "intents.json")

with open(intents_file, "r") as file:
    intents = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()

    for intent, data in intents.items():
        for pattern in data["patterns"]:
            if pattern in user_input:
                return random.choice(data["responses"])
    return random.choice(intents["unknown"]["responses"])

def chatbot():
    print("Chatbot: Hello! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if "quit" in user_input.lower():
            print("Chatbot:", random.choice(intents["goodbye"]["responses"]))
            break
        response = get_response(user_input)
        print("Chatbot:", response)

if __name__ == "__main__":
    chatbot()
