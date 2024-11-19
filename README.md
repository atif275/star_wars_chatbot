
# Star Wars Chatbot

This project is a Docker-composed chatbot designed to interactively share and discuss Star wars. It uses the OpenAI API to generate responses and is containerized with Docker for streamlined setup and deployment. The Docker Compose configuration simplifies the process of setting up multiple services, including the Flask API and Streamlit interface, which work together seamlessly.

## Prerequisites

- **Docker**: Ensure Docker is installed on your system. Refer to the [Docker installation guide](https://docs.docker.com/get-docker/) if needed.
- **Docker Compose**: Required for managing multiple containers. You can refer to the [Docker Compose installation guide](https://docs.docker.com/compose/install/) if necessary.
- **WSL Terminal for Windows Users**: For Windows users, it is recommended to use the WSL terminal to ensure compatibility with Docker commands.
- **OpenAI API Key**: Required to access OpenAI’s language models.

## Getting Started

1. Clone the repository to your local machine:
   ```bash
   git clone 
   ```

2. Navigate to the main project directory:
   ```bash
   cd star_wars_chatbot/chat_bot-main
   ```

3. **Configure Environment Variables**:
   - In the `.env` file, add your OpenAI API key and set the necessary ports for Streamlit and Flask:
     ```plaintext
     OPENAI_API_KEY=YOUR_OPENAI_API_KEY
     MODE=init
     STREAMLIT_PORT=8501
     FLASK_PORT=5000
     ```

## Project Setup

You'll need to use two terminals for the setup and operation of this chatbot.

### Terminal 1

1. Go to the project directory:
   ```bash
   cd star_wars_chatbot/chat_bot-main
   ```

2. Use Docker Compose to build and start the services:
   ```bash
   docker-compose build
   docker-compose up
   ```

### Terminal 2

1. Open a terminal (Windows users should use the WSL terminal for compatibility).

2. Go to the project directory:
   ```bash
   cd star_wars_chatbot/chat_bot-main
   ```
3. Set executable permissions for `c.sh` and start it:
   ```bash
   chmod +x c.sh
   ./c.sh
   ```

## Changing Modes

By default, the mode is set to `init`. You can change the mode in two ways:

1. **Edit the .env File**: Open the `.env` file and update the `MODE` variable to one of the supported modes:
   ```plaintext
   MODE=init
   ```
   Supported modes are:
   - `init`
   - `rag` Creates Vector Database
   - `api` Starts Flask Sever

2. **Specify the Mode with Docker Compose Command**: Alternatively, you can set the mode directly in the command line when running Docker Compose:
   ```bash
   MODE=api docker-compose up
   ```

This flexibility allows you to easily switch between different operational modes as needed.


## Running the Chatbot

After following the setup instructions, the chatbot should be up and running. Access the chatbot and interact with it as per the configured endpoints or user interface setup.

---
