import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv  # Import load_dotenv from python-dotenv
from services.chatbot_services import run_chatbot

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    query = data.get('query')
    api_key = data.get('api_key')

    # Log the received query for debugging (be cautious with sensitive information)
    print(f"\n\n\033[1;32mReceived the query:\033[0m {query}")

    response = run_chatbot(api_key, query)

    return jsonify({"response": response}), 200

if __name__ == '__main__':
    # Get the port from the environment variable, default to 5000 if not set
    port = int(os.getenv("FLASK_PORT", 5000))
    print(f"Starting server on port {port}")
    app.run(host='0.0.0.0', debug=True, port=port)