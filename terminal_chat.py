import ollama

def chat():
    print("🤖 Terminal Chatbot (Ctrl+C to exit)\n")
    messages = []
    
    while True:
        try:
            user_input = input("You: ")
            if not user_input.strip():
                continue
            
            messages.append({"role": "user", "content": user_input})
            
            print("Bot: ", end="", flush=True)
            response = ""
            
            stream = ollama.chat(model="llama3.2", messages=messages, stream=True)
            for chunk in stream:
                content = chunk['message']['content']
                print(content, end="", flush=True)
                response += content
            
            print("\n")
            messages.append({"role": "assistant", "content": response})
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    chat()
