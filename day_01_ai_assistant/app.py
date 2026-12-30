import streamlit as st
from llm_service import ask_ai

st.set_page_config(
    page_title="Welcome To Day 1 AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# 1. Inject CSS targeting the container's key class
st.html("""
<style>
    .st-key-welcome_box {
        background-color:#add8e6; /*Light blue background */
        border: 6px solid #ff4b4b; /* Dark red border */
        border-radius: 10px;       /* Rounded corners */
        padding: 20px;             /* Inner spacing */
    }
    
    /* Scale down h1 slightly and prevent awkward wrapping */
    .st-key-welcome_box h1 {
        color: #0b3954;
        font-size: 1.85rem; /* Default Streamlit h1 is ~2.75rem */
        white-space: nowrap;
    }
    
    /* Optional: Customize text color inside the container */
    .st-key-welcome_box h3, .st-key-welcome_box p {
        color: #0b3954;
    }
    
    /* Force full-color emoji rendering inside headings */
    .color-emoji {
        font-family: "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif;
        font-weight: normal;
        }
</style>
""")

with st.container(key="welcome_box"):
     st.markdown('# <span class="color-emoji">🤖</span> Welcome To Day 1 AI Assistant', unsafe_allow_html=True)
     st.write("Ask me anything about AI, Python, productivity, or learning.")

SYSTEM_PROMPT = """
You are a friendly AI tutor for beginner students.
Explain concepts clearly.
Use simple examples.
Avoid unnecessary jargon.
Make explanations concise and easy to understand.
Give bulleted lists when possible.
Give diagrams or ASCII art when possible.
When possible, give short practical examples.
"""

# list = ["",""], tuple = ("",""), set{"",""}, dic = [{"name": , key:value },{}]
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


user_prompt = st.chat_input("Ask your question...")

if user_prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            ai_response = ask_ai(st.session_state.messages)
            st.markdown(ai_response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })
