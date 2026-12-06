
import streamlit as st
import requests

# Configure application
st.set_page_config(
    page_title="AI IT Service Desk",
    page_icon="🤖",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/chat"

st.title("🤖 AI IT Service Desk Assistant")

st.write(
    "Welcome! I can help you with IT-related "
    "questions, troubleshooting and support tickets."
)

# Sidebar
with st.sidebar:
    st.header("IT Support")
    st.write("AI-powered employee support")
    st.divider()
    st.write("Version: 0.1")
    st.write("Environment: Development")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user question
if prompt := st.chat_input("Describe your IT issue..."):

    # Display and save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Call FastAPI backend
    with st.chat_message("assistant"):

        with st.spinner("Contacting IT Service Desk..."):

            try:
                response = requests.post(
                    API_URL,
                    json={
                        "message": prompt,
                        "user_id": "employee001"
                    },
                    timeout=30
                )

                response.raise_for_status()

                result = response.json()

                answer = result["response"]

            except requests.exceptions.RequestException as e:

                answer = f"Backend connection error: {e}"

            except (ValueError, KeyError) as e:

                answer = f"Invalid backend response: {e}"

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
