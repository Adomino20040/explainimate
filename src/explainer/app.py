import streamlit as st
from role import SYSTEM_PROMPT
from pipeline import generate

st.markdown("<h1 style='text-align: center;'>Explainimate</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Describe a concept, and watch it come to life as an animation. Powered by <a href='https://www.manim.community' target='_blank'>Manim</a>.</p>", unsafe_allow_html=True)

# Memory that survives Streamlit's re-runs
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"role": "system", "content": SYSTEM_PROMPT}]
if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("New chat"):
    st.session_state.chat_history = [{"role": "system", "content": SYSTEM_PROMPT}]
    st.session_state.messages = []
    st.rerun()

# Show the conversation so far
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["type"] == "video":
            st.video(msg["content"])
        else:
            st.write(msg["content"])

# The chat box
user_text = st.chat_input("Describe what you'd like to see...")

if user_text:
    with st.chat_message("user"):
        st.write(user_text)
    st.session_state.messages.append({"role": "user", "type": "text", "content": user_text})
    st.session_state.chat_history.append({"role": "user", "content": user_text})

    with st.chat_message("assistant"):
        with st.spinner("Making your animation..."):
            success, result = generate(st.session_state.chat_history)

        if success:
            st.video(result)
            st.session_state.messages.append({"role": "assistant", "type": "video", "content": result})
        else:
            sorry = "Sorry, I couldn't make this one work after 3 tries."
            with st.expander("Show error"):
                st.code(result)
            st.write(sorry)
            st.session_state.messages.append({"role": "assistant", "type": "text", "content": sorry})