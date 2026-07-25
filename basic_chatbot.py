import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey, how's it going?"],
    "hi": ["Hey!", "Hello!"],
    "how are you": ["I'm fine, thanks!", "Doing great, what about you?"],
    "what is your name": ["I'm just a simple chatbot.", "You can call me PyBot."],
    "bye": ["Goodbye!", "See you later!", "Bye, take care!"],
    "thank you": ["You're welcome!", "No problem!"],
    "thanks": ["Anytime!", "You're welcome!"]
}

def get_response(user_input):
    text = user_input.lower().strip()

    for key in responses:
        if key in text:
            return random.choice(responses[key])

    return "Sorry, I didn't understand that. Can you rephrase?"


def chat():
    print("Chatbot: Hi! Type 'bye' to end the chat.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower().strip() == "bye":
            print("Chatbot:", random.choice(responses["bye"]))
            break

        reply = get_response(user_input)
        print("Chatbot:", reply)


if __name__ == "__main__":
    chat()
