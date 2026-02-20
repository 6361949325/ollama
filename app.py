import streamlit as st
import requests
from streamlit_lottie import st_lottie
from ollama_logic import OllamaBackend

# Page configuration for a premium, clean look
st.set_page_config(
    page_title="Ollama Chatbot", 
    page_icon="🤖", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Function to load lottie animation
def load_lottieurl(url: str):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None

# Load a more futuristic 3D AI animation
lottie_ai = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_myejioos.json")

# Modern Gradient UI Styling
st.markdown("""
    <style>
    /* Global Background with Gradient */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #ffffff;
    }
    
    /* Header Styling */
    .chat-header {
        font-family: 'Poppins', sans-serif;
        color: #ffffff;
        text-align: center;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 10px;
        padding-top: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .chat-subtitle {
        font-family: 'Poppins', sans-serif;
        color: #f0f0f0;
        text-align: center;
        font-size: 1.2rem;
        font-weight: 300;
        margin-bottom: 30px;
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 10px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(255, 255, 255, 0.5);
    }
    
    /* Chat Message Styling */
    div[data-testid="stChatMessage"] {
        background-color: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        margin-bottom: 15px;
        padding: 15px;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%) !important;
        border-right: 2px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Input Box Styling */
    .stChatInputContainer {
        background-color: rgba(255, 255, 255, 0.2);
        border-radius: 25px;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;700&display=swap" rel="stylesheet">
    """, unsafe_allow_html=True)

# Top UI: Animation and Title
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if lottie_ai:
        st_lottie(lottie_ai, height=180, key="ai_animation")
    st.markdown('<h1 class="chat-header">🤖 AI Assistant</h1>', unsafe_allow_html=True)
    st.markdown('<p class="chat-subtitle">Powered by Ollama Llama 3.2</p>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Initialize backend in session state
if "backend" not in st.session_state:
    st.session_state.backend = OllamaBackend()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.markdown("<h2 style='color: #ffffff; font-family: Poppins;'>⚙️ Settings</h2>", unsafe_allow_html=True)
    if st.button("🔄 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("<p style='color: #ffffff; font-family: Poppins;'>✅ Status: Online</p>", unsafe_allow_html=True)
    st.markdown("<p style='color: rgba(255,255,255,0.7); font-family: Poppins;'>Model: Llama 3.2</p>", unsafe_allow_html=True)
    st.markdown("<p style='color: rgba(255,255,255,0.7); font-family: Poppins;'>Version: 2.0</p>", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("💬 Type your message here..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get streaming response from backend
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        # Prepare message history for Ollama
        api_messages = [
            {"role": m["role"], "content": m["content"]} 
            for m in st.session_state.messages
        ]
        
        # Stream the response
        for chunk in st.session_state.backend.generate_response(api_messages):
            full_response += chunk
            # Add a "glitch" cursor effect while streaming
            cursor = "█" if len(full_response) % 2 == 0 else " "
            response_placeholder.markdown(full_response + cursor)
        
        response_placeholder.markdown(full_response)
        
    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
