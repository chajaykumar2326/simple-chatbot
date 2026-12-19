import ollama

history = [{"role": "system", "content": "You are a friendly, helpful assistant."}]

print("Chatbot ready! Type 'quit' to exit.")
while True:
    user = input("You: ")
    if user.lower() == "quit":
        break
    history.append({"role": "user", "content": user})
    response = ollama.chat(model="llama3.2", messages=history)
    reply = response["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    print("Bot:", reply)
