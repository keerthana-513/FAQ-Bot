"""CodeAlpha AI Internship - Task 2: Chatbot for FAQs (Streamlit chat UI)"""
import streamlit as st

from chatbot import FAQBot

st.set_page_config(page_title="CodeAlpha FAQ Chatbot", page_icon="🤖")
st.title("🤖 CodeAlpha Internship FAQ Chatbot")
st.caption("CodeAlpha AI Internship - Task 2")


@st.cache_resource
def load_bot():
    return FAQBot()


bot = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant",
         "content": "Hi! I can answer questions about the CodeAlpha AI internship "
                    "(tasks, deadlines, submission, certificates). What would you like to know?"}
    ]

with st.sidebar:
    st.header("Try asking")
    for q in ["What are the tasks?", "When is the last date to submit?",
              "How many tasks must I complete?", "How do I name my GitHub repo?",
              "How can I contact CodeAlpha?"]:
        st.write(f"- {q}")
    show_debug = st.checkbox("Show match score")
    if st.button("Clear chat"):
        del st.session_state["messages"]
        st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

if prompt := st.chat_input("Type your question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    reply, score, matched = bot.answer(prompt)
    with st.chat_message("assistant"):
        st.write(reply)
        if show_debug:
            st.caption(f"similarity: {score:.2f} | matched FAQ: {matched}")
    st.session_state.messages.append({"role": "assistant", "content": reply})
