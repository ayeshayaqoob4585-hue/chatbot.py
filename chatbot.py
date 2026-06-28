print("================================")
print("     Welcome to AI Chatbot")
print("================================")
print("Type 'bye' to exit the chatbot.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! Nice to meet you.")
 
    elif user_input == "how are you":
        print("Bot: I am fine. Thank you for asking.")

    elif user_input == "what is your name":
        print("Bot: My name is AI Chatbot.")

    elif user_input == "good morning":
        print("Bot: Good Morning! Have a great day.")

    elif user_input == "good evening":
        print("Bot: Good Evening!")

    elif user_input == "who made you":
        print("Bot: I was created as a Rule-Based AI Chatbot project.")

    elif user_input == "help":
        print("Bot: You can ask me:")
        print("- hello")
        print("- hi")
        print("- how are you")
        print("- what is your name")
        print("- who made you")
        print("- good morning")
        print("- good evening")
        print("- bye")

    elif user_input == "thank you":
        print("Bot: You are welcome!")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I do not understand that.")