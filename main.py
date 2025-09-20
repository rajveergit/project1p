import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import time

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Boom AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for ChatGPT-inspired styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global styling */
    .stApp {
        background-color: #343541 !important;
        color: #ececf1 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    
    /* Hide default Streamlit elements */
    .stApp > header {
        background-color: transparent !important;
    }
    
    .stApp > div > div > div > div {
        padding-top: 0 !important;
    }
    
    /* Main header styling - ChatGPT inspired */
    .main-header {
        background: linear-gradient(135deg, #10a37f 0%, #1a7f64 100%);
        padding: 1.5rem 0;
        margin: -1rem -1rem 0 -1rem;
        text-align: center;
        border-radius: 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        position: sticky;
        top: 0;
        z-index: 100;
    }
    
    .main-header h1 {
        color: white;
        font-size: 2rem;
        margin: 0;
        font-weight: 600;
        letter-spacing: -0.02em;
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 0.95rem;
        margin: 0.5rem 0 0 0;
        font-weight: 400;
    }
    
    /* Chat container - ChatGPT style with curved edges */
    .chat-container {
        background: #343541;
        border-radius: 20px;
        padding: 1rem;
        margin: 1rem 0;
        min-height: calc(100vh - 200px);
        max-height: none;
        overflow-y: auto;
        border: 2px solid #40414f;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* Message styling - ChatGPT inspired with curved edges */
    .message-container {
        display: flex;
        flex-direction: column;
        width: 100%;
        margin: 0.5rem 0;
    }
    
    .user-message-container {
        background: #343541;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        border: 1px solid #40414f;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }
    
    .assistant-message-container {
        background: #444654;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        border: 1px solid #40414f;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }
    
    .message-content {
        max-width: 768px;
        margin: 0 auto;
        padding: 0 1rem;
        display: flex;
        align-items: flex-start;
        gap: 1rem;
    }
    
    .user-avatar {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #10a37f 0%, #1a7f64 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        color: white;
        font-weight: 700;
        flex-shrink: 0;
        box-shadow: 0 2px 8px rgba(16, 163, 127, 0.3);
    }
    
    .assistant-avatar {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #ab68ff 0%, #8b5cf6 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        color: white;
        font-weight: 700;
        flex-shrink: 0;
        box-shadow: 0 2px 8px rgba(171, 104, 255, 0.3);
    }
    
    .user-message-text {
        background: transparent;
        color: #ececf1;
        padding: 0;
        margin: 0;
        border-radius: 0;
        box-shadow: none;
        word-wrap: break-word;
        line-height: 1.7;
        font-size: 1.1rem;
        font-weight: 500;
        flex: 1;
    }
    
    .assistant-message-text {
        background: transparent;
        color: #ececf1;
        padding: 0;
        margin: 0;
        border-radius: 0;
        box-shadow: none;
        word-wrap: break-word;
        line-height: 1.7;
        font-size: 1.1rem;
        font-weight: 500;
        flex: 1;
    }
    
    /* Chat input styling - ChatGPT style with curved edges */
    .stChatInput > div {
        background: #343541 !important;
        border: 2px solid #40414f !important;
        border-radius: 20px !important;
        padding: 1rem 1.5rem !important;
        margin: 1rem 0 !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    .stChatInput > div > div > div > textarea {
        background: transparent !important;
        color: #ececf1 !important;
        border: none !important;
        font-size: 1.1rem !important;
        line-height: 1.6 !important;
        resize: none !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
    }
    
    .stChatInput > div > div > div > textarea::placeholder {
        color: #8e8ea0 !important;
        font-weight: 400 !important;
    }
    
    .stChatInput > div > div > div > textarea:focus {
        outline: none !important;
        box-shadow: none !important;
        border: none !important;
    }
    
    .stChatInput > div:focus-within {
        border-color: #10a37f !important;
        box-shadow: 0 0 0 3px rgba(16, 163, 127, 0.1) !important;
    }
    
    /* Button styling - ChatGPT inspired with curved edges */
    .stButton > button {
        background: #10a37f !important;
        color: white !important;
        border: none !important;
        border-radius: 15px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        font-family: 'Inter', sans-serif !important;
        font-size: 1rem !important;
        box-shadow: 0 3px 12px rgba(16, 163, 127, 0.3) !important;
    }
    
    .stButton > button:hover {
        background: #0d8f6f !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(16, 163, 127, 0.4) !important;
    }
    
    /* Sidebar styling with curved edges */
    .css-1d391kg {
        background: #202123 !important;
        border-right: 1px solid #40414f !important;
        border-radius: 0 20px 20px 0 !important;
    }
    
    .css-1d391kg .stSelectbox > div > div {
        background: #40414f !important;
        border: 2px solid #565869 !important;
        color: #ececf1 !important;
        border-radius: 12px !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    .css-1d391kg .stSlider > div > div > div {
        background: #40414f !important;
        border-radius: 10px !important;
    }
    
    .css-1d391kg .stSlider > div > div > div > div {
        background: #10a37f !important;
        border-radius: 10px !important;
    }
    
    /* Sidebar text styling */
    .css-1d391kg h1, .css-1d391kg h2, .css-1d391kg h3 {
        color: #ececf1 !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
    }
    
    .css-1d391kg p, .css-1d391kg div {
        color: #ececf1 !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    /* Loading animation - ChatGPT style */
    .typing-animation {
        display: flex;
        align-items: center;
        gap: 4px;
        padding: 0.5rem 0;
    }
    
    .typing-dot {
        width: 8px;
        height: 8px;
        background: #10a37f;
        border-radius: 50%;
        animation: typing 1.4s infinite ease-in-out;
    }
    
    .typing-dot:nth-child(1) { animation-delay: -0.32s; }
    .typing-dot:nth-child(2) { animation-delay: -0.16s; }
    
    @keyframes typing {
        0%, 80%, 100% { 
            transform: scale(0.8);
            opacity: 0.5;
        }
        40% { 
            transform: scale(1);
            opacity: 1;
        }
    }
    
    /* Scrollbar styling */
    .chat-container::-webkit-scrollbar {
        width: 8px;
    }
    
    .chat-container::-webkit-scrollbar-track {
        background: #343541;
    }
    
    .chat-container::-webkit-scrollbar-thumb {
        background: #565869;
        border-radius: 4px;
    }
    
    .chat-container::-webkit-scrollbar-thumb:hover {
        background: #8e8ea0;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 1.5rem !important;
        }
        
        .message-content {
            padding: 0 0.5rem;
        }
        
        .stChatInput > div {
            margin: 0.5rem 0 !important;
        }
    }
    
    /* Hover effects for interactivity */
    .message-container:hover {
        background: rgba(255, 255, 255, 0.02);
        transition: background 0.2s ease;
    }
    
    /* Copy button styling with curved edges */
    .copy-button {
        background: #40414f;
        color: #8e8ea0;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 0.75rem;
        font-size: 0.9rem;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        opacity: 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }
    
    .assistant-message-container:hover .copy-button {
        opacity: 1;
        transform: translateY(-1px);
    }
    
    .copy-button:hover {
        background: #565869;
        color: #ececf1;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    /* Enhanced header styling */
    .main-header h1 {
        color: white;
        font-size: 2.2rem;
        margin: 0;
        font-weight: 700;
        letter-spacing: -0.02em;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1rem;
        margin: 0.5rem 0 0 0;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'groq_client' not in st.session_state:
    try:
        st.session_state.groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    except Exception as e:
        st.session_state.groq_client = None
        st.error("Failed to initialize Groq client. Please check your API key.")

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 ChatGPT-Style Assistant</h1>
    <p>Powered by Groq's LLaMA 3.3 70B Model</p>
</div>
""", unsafe_allow_html=True)

# Sidebar for settings
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    
    # Model selection
    model = st.selectbox(
        "Select Model",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "llama-3.1-70b-versatile"],
        index=0,
        help="Choose the AI model for responses"
    )
    
    # Temperature setting
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Controls randomness in responses"
    )
    
    st.markdown("---")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    # Export chat button
    if st.button("📄 Export Chat", use_container_width=True):
        if st.session_state.messages:
            chat_text = ""
            for msg in st.session_state.messages:
                role = "User" if msg["role"] == "user" else "Assistant"
                chat_text += f"{role}: {msg['content']}\n\n"
            st.download_button(
                label="Download Chat",
                data=chat_text,
                file_name=f"chat_export_{int(time.time())}.txt",
                mime="text/plain"
            )
    
    st.markdown("---")
    
    # API status
    st.markdown("### 🔗 API Status")
    if st.session_state.groq_client:
        st.success("✅ Connected")
    else:
        st.error("❌ Connection Failed")
    
    # Statistics
    if st.session_state.messages:
        st.markdown("### 📊 Statistics")
        user_msgs = len([m for m in st.session_state.messages if m["role"] == "user"])
        assistant_msgs = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        st.metric("Messages", f"{user_msgs + assistant_msgs}")
        st.metric("Conversations", f"{assistant_msgs}")

# Main chat interface
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

# Display chat messages with ChatGPT-style layout
for i, message in enumerate(st.session_state.messages):
    if message["role"] == "user":
        st.markdown(f'''
        <div class="user-message-container">
            <div class="message-content">
                <div class="user-avatar">U</div>
                <div class="user-message-text">{message["content"]}</div>
            </div>
        </div>
        ''', unsafe_allow_html=True)
    else:
        # Add copy button functionality with proper escaping
        escaped_content = message["content"].replace("'", "\\'").replace('"', '\\"').replace('\n', '\\n')
        st.markdown(f'''
        <div class="assistant-message-container">
            <div class="message-content">
                <div class="assistant-avatar">AI</div>
                <div class="assistant-message-text">{message["content"]}</div>
                <button class="copy-button" onclick="copyToClipboard('{escaped_content}')">Copy</button>
            </div>
        </div>
        ''', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Chat input with enhanced styling
user_input = st.chat_input("Message ChatGPT-Style Assistant...")

if user_input:
    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Show typing animation while processing
    with st.empty():
        st.markdown("""
        <div class="assistant-message-container">
            <div class="message-content">
                <div class="assistant-avatar">AI</div>
                <div class="typing-animation">
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    try:
        if st.session_state.groq_client:
            # Get AI response
            chat_completion = st.session_state.groq_client.chat.completions.create(
                messages=[
                    {"role": "user", "content": user_input}
                ],
                model=model,
                temperature=temperature,
            )
            
            assistant_response = chat_completion.choices[0].message.content
            
            # Add assistant response to session state
            st.session_state.messages.append({"role": "assistant", "content": assistant_response})
            
            # Rerun to display the new messages
            st.rerun()
        else:
            st.error("API client not initialized. Please check your API key in the environment variables.")
            
    except Exception as e:
        st.error(f"Error: {str(e)}")
        st.session_state.messages.append({"role": "assistant", "content": "Sorry, I encountered an error. Please try again."})

# Footer with ChatGPT-style styling
st.markdown("""
<div style='text-align: center; color: #8e8ea0; padding: 2rem 1rem; font-size: 0.9rem;'>
    <p>Built with ❤️ using Streamlit and Groq AI</p>
    <p style='margin-top: 0.5rem; opacity: 0.7;'>ChatGPT-style interface inspired design</p>
</div>
""", unsafe_allow_html=True)

# Add JavaScript for enhanced interactivity
st.markdown("""
<script>
// Auto-scroll to bottom when new messages are added
function scrollToBottom() {
    const chatContainer = document.querySelector('.chat-container');
    if (chatContainer) {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }
}

// Scroll to bottom on page load
window.addEventListener('load', scrollToBottom);

// Add smooth scrolling behavior
document.addEventListener('DOMContentLoaded', function() {
    const chatContainer = document.querySelector('.chat-container');
    if (chatContainer) {
        chatContainer.style.scrollBehavior = 'smooth';
    }
});

// Enhanced copy functionality
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        // Show temporary feedback
        const button = event.target;
        const originalText = button.textContent;
        button.textContent = 'Copied!';
        button.style.background = '#10a37f';
        setTimeout(() => {
            button.textContent = originalText;
            button.style.background = '#40414f';
        }, 2000);
    });
}
</script>
""", unsafe_allow_html=True)