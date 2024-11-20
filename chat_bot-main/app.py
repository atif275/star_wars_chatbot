import streamlit as st
from utils.chat_history_manager import load_chat_history, save_chat_history
from dotenv import load_dotenv
import requests
import os

load_dotenv()

# Get Flask backend URL and port from environment variables, with default values as fallback
FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
FLASK_BACKEND_URL = f"http://localhost:{FLASK_PORT}/chat"

def run_UI(api_key):
    st.title("Star Wars BOT")
    st.markdown(
        """
        <style>
        .user-msg {
            background-color: gray;
            padding: 10px;
            border-radius: 10px;
            text-align: right;
            width: fit-content;
            float: right;
            clear: both;
            margin: 5px 0;
        }
        .bot-msg {
            padding: 10px;
            border-radius: 10px;
            text-align: left;
            width: fit-content;
            float: left;
            clear: both;
            margin: 5px 0;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    
    # Load existing chat history if not already in session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = load_chat_history(api_key)

    # Display existing chat history
    for message in st.session_state.chat_history:
        st.markdown(
            f"<div class='user-msg'>{message['user']}</div>",
            unsafe_allow_html=True,
        )
        st.write("")

        st.markdown(
            f"<div class='bot-msg'>{message['bot']}</div>",
            unsafe_allow_html=True,
        )
        st.write("")

    query = st.chat_input("Enter your message here:")

    if query and api_key:
        # Send request to Flask backend with API key
        response = requests.post(
            FLASK_BACKEND_URL,
            json={"query": query, "api_key": api_key}
        )

        if response.status_code == 200:
            # Get the bot's response from the JSON
            bot_response = response.json().get("response")
            st.session_state.chat_history.append({"user": query, "bot": bot_response})
            
            # Save updated chat history
            save_chat_history(api_key, st.session_state.chat_history)
            
            # Display the new messages in the same way as before
            st.markdown(
                f"<div class='user-msg'>{query}</div>",
                unsafe_allow_html=True,
            )
            st.write("")

            st.markdown(
                f"<div class='bot-msg'>{bot_response}</div>",
                unsafe_allow_html=True,
            )
            st.write("")
             
        else:
            st.error("Failed to send message.")

def main():
    # Check if the API key is already stored in session state
    if 'api_key' not in st.session_state:
        api_key = st.text_input("Enter your OpenAI API key:", type="password")
        if api_key:
            st.session_state['api_key'] = api_key
            st.success("API Key stored in session!")
            st.session_state.chat_history = load_chat_history(api_key)
    
    # Run the chatbot if the API key is available
    if 'api_key' in st.session_state and st.session_state['api_key']:
        run_UI(st.session_state['api_key'])
    else:
        st.info("Please enter your OpenAI API key to start the chatbot.")

if __name__ == "__main__":
    print("Chatbot is ready to go...")
    main()
