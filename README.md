

# **Star Wars Chatbot**

This project is a **Dockerized chatbot** designed to interactively share, discuss, and explore topics related to the **Star Wars universe**. The chatbot leverages the **OpenAI API** to generate insightful and engaging responses. With a containerized architecture managed via **Docker Compose**, the setup and deployment process is streamlined for seamless operation.

The system includes:
- A **Flask API** for backend logic.
- A **Streamlit interface** for user interaction.
- An environment supporting multiple operational modes (e.g., initialization, RAG for vector database creation, and API hosting).

---

## **Prerequisites**

Before setting up the project, ensure the following prerequisites are met:

1. **Docker**:
   - Docker is required for containerization. Follow the [Docker installation guide](https://docs.docker.com/get-docker/) to install Docker.
2. **Docker Compose**:
   - Required for managing multiple containers. Follow the [Docker Compose installation guide](https://docs.docker.com/compose/install/) if necessary.
3. **WSL Terminal (Windows Users)**:
   - For Windows users, using the **WSL terminal** ensures compatibility with Docker commands.
4. **OpenAI API Key**:
   - Obtain an API key from OpenAI. This key is necessary for accessing the language models.

---

## **Getting Started**

### **1. Clone the Repository**

Clone the repository to your local machine:
```bash
git clone git@github.com:little-sense/star_wars_chatbot.git
```

### **2. Navigate to the Project Directory**

Move into the main project directory:
```bash
cd star_wars_chatbot/chat_bot-main
```

### **3. Configure Environment Variables**

Create or update the `.env` file to include the following configurations:
```plaintext
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
MODE=init
STREAMLIT_PORT=8501
FLASK_PORT=5001
```
- Replace `YOUR_OPENAI_API_KEY` with your actual OpenAI API key.
- Set the `MODE` variable to one of the supported modes:
  - `init` (default): Initialization mode.
  - `rag`: Creates a vector database for retrieval-augmented generation.
  - `api`: Starts the Flask server.

---

## **Project Setup**

You will need two terminals to set up and operate the chatbot.

### **Terminal 1: Build and Start Services**

1. Navigate to the project directory:
   ```bash
   cd star_wars_chatbot/chat_bot-main
   ```

2. Build and start the services using Docker Compose:
   ```bash
   docker compose build
   docker compose up
   ```

### **Terminal 2: Execute Auxiliary Script**

1. Open another terminal. (Windows users should use the **WSL terminal**.)

2. Navigate to the project directory:
   ```bash
   cd star_wars_chatbot/chat_bot-main
   ```

3. Grant executable permissions to the auxiliary script (`c.sh`) and run it:
   ```bash
   chmod +x c.sh
   ./c.sh
   ```

---

## **Changing Modes**

The chatbot supports multiple operational modes that can be adjusted based on requirements. 

### **Option 1: Modify `.env` File**

Update the `MODE` variable in the `.env` file:
```plaintext
MODE=api
```
Supported modes:
- **`init`**: Initialization mode.
- **`rag`**: Creates a vector database for retrieval-augmented generation.
- **`api`**: Starts the Flask server.

### **Option 2: Specify Mode via Command Line**

Alternatively, you can specify the mode directly when starting Docker Compose:
```bash
MODE=rag docker-compose up
```

---

## **Running the Chatbot**

After completing the setup:
1. **Access the Chatbot**:
   - Visit the Streamlit interface at `http://localhost:8501`.
   - The Flask server will be running at `http://localhost:5001`.
2. **Interactivity**:
   - Engage with the chatbot to explore Star Wars topics.
   - Depending on the mode (`rag`, `api`), the chatbot supports retrieval-augmented responses or direct interactions.

---

## **Troubleshooting**

- **Docker Not Found**: Ensure Docker is installed and running by executing `docker --version`.
- **API Key Issues**: Verify your OpenAI API key in the `.env` file.
- **Port Conflicts**: If ports `8501` or `5001` are in use, update the `.env` file with alternative port values.



