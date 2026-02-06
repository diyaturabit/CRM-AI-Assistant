import streamlit as st
import requests

API_URL = "http://192.168.1.70:5001/chat"

st.set_page_config(page_title="AI Support Assistant")
st.title("🧠 AI Support Assistant")

# ✅ INIT CHAT MEMORY
if "messages" not in st.session_state:
    st.session_state.messages = []

# ✅ DISPLAY HISTORY
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ✅ INPUT BOX (NO BUTTON!)
user_input = st.chat_input("Type your message...")

if user_input:
    # 1️⃣ Add user message immediately
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # 2️⃣ Call backend
    try:
        res = requests.post(API_URL, json={"message": user_input}, timeout=30)

        if res.status_code == 200:
            bot_reply = res.json()["reply"]
        else:
            bot_reply = f"❌ {res.text}"

    except Exception as e:
        bot_reply = f"❌ Backend error: {e}"

    # 3️⃣ Add assistant reply IMMEDIATELY
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    with st.chat_message("assistant"):
        st.markdown(bot_reply)
