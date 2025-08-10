import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000/ask"

st.set_page_config(page_title="AI Mental Health Therapist", layout="wide")
st.title("🧠 Curely - AI Mental Health Therapist")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat input
user_input = st.chat_input("What's on your mind today?")
if user_input:
    # User ka message add karo
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Backend request
    try:
        response = requests.post(BACKEND_URL, json={"message": user_input})
        backend_message = response.json().get("response", "Error: No response from backend")
    except Exception as e:
        backend_message = f"Error: {str(e)}"

    # Assistant ka reply add karo
    st.session_state.chat_history.append({"role": "assistant", "content": backend_message})

# Chat history display
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


