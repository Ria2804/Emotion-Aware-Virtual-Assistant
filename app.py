import streamlit as st
from emotion_model import detect_emotion
from llm_response import generate_response

st.set_page_config(page_title="Emotion-Aware Virtual Assistant")

st.title("Emotion-Aware Virtual Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input (press Enter to send)
user_input = st.chat_input("Type your message and press Enter")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Emotion detection
    emotion = detect_emotion(user_input)

    # Generate assistant response
    assistant_reply = generate_response(user_input, emotion)

    # Show assistant message
    response_text = f"**Detected Emotion:** {emotion}\n\n{assistant_reply}"

    st.session_state.messages.append(
        {"role": "assistant", "content": response_text}
    )

    with st.chat_message("assistant"):
        st.markdown(response_text)
