"""Web interface for the local AI chatbot."""

import threading
import time

import streamlit as st

from ollama_client import OllamaError, get_ai_response


def request_in_background(messages, result):
    """Request a response without blocking the loading animation."""
    try:
        result["answer"] = get_ai_response(messages)
    except OllamaError as exc:
        result["error"] = str(exc)


st.title("🤖 My AI Chatbot")

# Retain conversation history across Streamlit reruns.
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input("Ask me anything...")

if user_message and user_message.strip():
    st.session_state.messages.append({"role": "user", "content": user_message})

    with st.chat_message("user"):
        st.markdown(user_message)

    result = {}
    thread = threading.Thread(
        target=request_in_background,
        args=(st.session_state.messages.copy(), result),
    )
    thread.start()

    loading = st.empty()
    dots = [".", "..", "..."]
    index = 0

    while thread.is_alive():
        loading.markdown(f"### {dots[index]}")
        index = (index + 1) % len(dots)
        time.sleep(0.4)

    thread.join()
    loading.empty()

    if "answer" in result:
        ai_message = result["answer"]
        st.session_state.messages.append({"role": "assistant", "content": ai_message})

        with st.chat_message("assistant"):
            st.markdown(ai_message)
    else:
        # Discard the failed turn so it does not pollute future requests.
        st.session_state.messages.pop()
        st.error(result.get("error", "No response received from Ollama. Please try again."))
