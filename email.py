import streamlit as st
import requests

st.set_page_config(page_title="AI Email UI", page_icon="🤖", layout="centered")
st.title("AI Email Interface")

# User input
email = st.text_input("", placeholder="Type your email query here...")

if st.button("Send") and email:
    with st.spinner("Processing..."):
        try:
            response = requests.post(
                "http://localhost:8001/email",
                json={"email": email}
            )
            if response.status_code == 200:
                data = response.json()
                bot_response = data.get("response", "No response")
            else:
                bot_response = f"Error: {response.status_code}"
        except Exception as e:
            bot_response = f"Error: {e}"

    # Show full-length response
    st.write(bot_response)  # or st.markdown(bot_response)
