
# ==========================================
# PROJECT 2: SIMPLE RULE-BASED CHATBOT
# PyNexia AI Internship - Week 1
# ==========================================

def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! Welcome. How can I help you?"

    elif "your name" in user_input:
        return "I am PyBot, your friendly chatbot!"

    elif "how are you" in user_input:
        return "I am doing great! Thanks for asking."

    elif "help" in user_input:
        return "Sure! You can ask me about my name or Python."

    elif "python" in user_input:
        return "Python is a popular programming language used in AI, ML and web development."

    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a wonderful day!"

    else:
        return "Sorry, I don't understand that. Can you ask something else?"


# Main program
print("====================================")
print("          WELCOME TO PYBOT")
print("====================================")
print("Type 'bye' to exit the chatbot.\n")

while True:

    user_message = input("You: ")

    response = chatbot_response(user_message)

    print("PyBot:", response)

    if "bye" in user_message.lower() or "goodbye" in user_message.lower():
        break
