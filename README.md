# 🤖 Ollama Chatbot (Cyberpunk Edition)

A premium, high-speed chatbot built with **Python**, **Streamlit**, and **Ollama (Llama 3.2)**.

## ✨ Features
- **Cyberpunk Neon UI**: Futuristic aesthetic with glowing effects and 3D animations.
- **Lightning Fast**: Streaming responses for an instant chat experience.
- **100% Local & Private**: All AI processing happens on your machine.
- **Pure Python**: Built entirely without external CSS/JS files.

## 🚀 Quick Start (Local)

### Prerequisites
1. Install [Ollama](https://ollama.com/).
2. Pull the model:
   ```bash
   ollama pull llama3.2
   ```

### Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Run
```bash
streamlit run app.py
```

## 🌐 Deployment Note (Vercel / Cloud)
> [!WARNING]
> **Ollama is a local AI service.** When you deploy this app to Vercel or any cloud provider, it will **not** be able to connect to the Ollama running on your local computer.
> To use this in the cloud, you would need to:
> 1. Use an API-based LLM (like Groq, OpenAI, or Gemini).
> 2. Host Ollama on a cloud server with a public IP.
> 3. Use a tunnel (like Ngrok) to expose your local Ollama (not recommended for production).

## 🛠️ Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python / Ollama
- **Animation**: Streamlit-Lottie
