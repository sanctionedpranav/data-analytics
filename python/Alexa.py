print("Hi! I am alexa how can I help you? Chai piyoge kyaa?? ")

while True:
    command = input("You: ").lower()
    
    if command == "stop":
        print("Goodbye!!!")
        break
    
    elif "hello" in command or "hi" in command or "hey" in command:
        print("Hello Sir! How can I help you?")
        
    elif "play music for me" in command or "play music" in command:
        print("Yes sir playing your favourite music.")
        
    else:
        print("Sorry I didn't understand this.")
        
    