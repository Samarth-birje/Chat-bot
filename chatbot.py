def get_response(user_input:str)->str:

    message = user_input.strip()
 
    if any(greet in message.lower() for greet in("hi", "hello", "hey")):
        return "Hello! How can I assist you today?"

    if "your name " in message:
        return "I am a chatbot created to assist you. You can call me Chatbot."
    
    if "help" in message:
        return "Sure! What do you need help with? You can ask me about our services, pricing, or anything else."
    
    if "what can you do" in message:
        return "I can answer your questions, provide information about our services, and assist you with common queries."
    
    if "how are you" in message:
        return "I'm just a program, but thanks for asking! How can I help you today?"
    
    if "what is your name" in message:
        return "I am a chatbot created to assist you. You can call me Chatbot."

    if "what services do you offer" in message:
        return { "I am a simple rule-based bot.\n"
            "- Try saying 'hi'\n"
            "- Ask 'what is your name?'\n"
            "- Ask 'how are you?'\n"
            "- Or type 'bye' to exit."}
    
    if "thank" in message:
        return "You're welcome! If you have any more questions, feel free to ask."
    
def chatbot():
    print("Welcome to the chatbot! type bye after the conversation to exit:" \
    "I am a simple rule-based bot.\n"
            "- Try saying 'hi'\n"
            "- Ask 'what is your name?'\n"
            "- Ask 'how are you?'\n"
            "- Or type 'bye' to exit.")
    while True:
        user_input = input("you:")
        if user_input.lower() == "bye":
            return "Goodbye! Have a great day!"
        response = get_response(user_input)
        print("chatbot:",response)

if __name__=="__main__":
    chatbot()
    

