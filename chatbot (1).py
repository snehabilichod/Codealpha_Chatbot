# Basic Chatbot

def chatbot():
    print("🤖 Chatbot: Hi! I'm your chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hi", "hello"]:
            print("🤖 Chatbot: Hello! How can I help you?")
        elif user_input in ["how are you", "how are you doing"]:
            print("🤖 Chatbot: I'm doing great, thanks for asking! 😊")
        elif user_input in ["what is your name", "who are you"]:
            print("🤖 Chatbot: I'm a simple chatbot built in Python.")
        elif user_input in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! Have a great day 👋")
            break
        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()
