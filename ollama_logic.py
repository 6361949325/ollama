import ollama

class OllamaBackend:
    def __init__(self, model_name="llama3.2"):
        self.model_name = model_name

    def generate_response(self, messages):
        """Generates a streaming response from Ollama."""
        try:
            stream = ollama.chat(
                model=self.model_name,
                messages=messages,
                stream=True,
            )
            for chunk in stream:
                yield chunk['message']['content']
        except Exception as e:
            yield f"Error: {str(e)}"

if __name__ == "__main__":
    # Test streaming
    backend = OllamaBackend()
    messages = [{'role': 'user', 'content': 'Say hello!'}]
    for content in backend.generate_response(messages):
        print(content, end='', flush=True)
