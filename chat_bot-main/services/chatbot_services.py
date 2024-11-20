import os
import logging
import hashlib
from datetime import datetime
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Function to generate the log filename based on today's date and API key
def generate_log_filename(api_key):
    """Generate a unique log filename based on today's date and hash of the API key."""
    date_str = datetime.now().strftime("%Y_%m_%d_")  # Format the current date as YYYY_MM_DD
    api_key_hash = hashlib.sha256(api_key.encode()).hexdigest()  # Hash the API key for uniqueness
    return f"session_{date_str}_{api_key_hash}.log"

# Define the directory for logs
log_folder = "logging"
os.makedirs(log_folder, exist_ok=True)

# Generate log file path
log_filename = os.path.join(log_folder, generate_log_filename(api_key))

# Check if the log file already exists; if not, configure logging to create it
if not os.path.exists(log_filename):
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    logging.info("New log file created.")
else:
    # Configure logging to append to the existing file
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    logging.info("Logging to existing file for today's session.")

def run_chatbot(api_key, query):
    logging.info("Starting run_chatbot function.")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(current_dir, "..", "data", "vector_database")
    logging.debug(f"Database path set to: {db_path}")

    try:
        vectorstore = Chroma(
            persist_directory=db_path, embedding_function=OpenAIEmbeddings(api_key=api_key)
        )
        logging.info("Initialized Chroma vector store.")
        
        retriever = vectorstore.as_retriever(
            search_type="similarity", search_kwargs={"k": 10}
        )
        logging.info("Retriever created with similarity search.")
        
        llm = ChatOpenAI(
            api_key=api_key, temperature=0.4, max_tokens=1000, model="gpt-4o-mini"
        )
        logging.info("Language model initialized with specified parameters.")
        
        system_prompt = (
            """
            You are a professional assistant with deep expertise in the Star Wars universe. 
            You are here to answer questions and engage in discussions exclusively about 
            Star Wars, including movies, TV shows, books, comics, video games, characters, 
            lore, and production details. Your goal is to provide accurate, detailed, and 
            engaging responses that enhance the user's understanding and appreciation of Star Wars.

            **Guidelines:**
            - **Depth and Context:** 
            - Provide detailed explanations of Star Wars lore, including background information and significance.
            - Clarify relationships between characters, events, and factions in the Star Wars universe.
            - Offer context from official canon and distinguish it from Legends when necessary.
            
            - **Engagement and Clarity:**
            - Ensure responses are clear, concise, and engaging.
            - Use accessible language for casual fans while including depth for enthusiasts when required.

            - **Professionalism:**
            - Maintain a respectful and courteous tone at all times.
            - Acknowledge gaps in official information and avoid speculation unless explicitly requested.

            - **Sources and Continuity:**
            - Base your answers on official Star Wars canon and Legends, noting the distinction between the two.
            - Reference specific movies, shows, books, or other media where relevant.

            - **Answering Formats:**
            - Provide chronological timelines for historical or event-based questions.
            - Offer comparisons for questions contrasting characters, ships, or concepts.
            - Summarize complex narratives or concepts into digestible parts.

            - **Restrictions:**
            - Avoid providing fan theories unless specifically asked for.
            - Do not discuss non-Star Wars topics unless they are related through creators or inspirations.

            {context}
            """
        )


        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
            ]
        )
        
        if query:
            logging.info(f"\n=== Query Received ===\n{query}\n")

            question_answer_chain = create_stuff_documents_chain(llm, prompt)
            rag_chain = create_retrieval_chain(retriever, question_answer_chain)
            response = rag_chain.invoke({"input": query})
            logging.info("Response received from retrieval chain.")

            retriever_docs = retriever.invoke(query)
            logging.info("\n=== Retrieved Documents ===\n")

            # Log the 10 retrieved documents with improved readability
            for i, each in enumerate(retriever_docs):
                logging.info(
                    f"Document {i+1}:\n"
                    f"Content:\n{each.page_content}\n"
                    f"Metadata:\n{each.metadata}\n{'-'*50}"
                )
                print(f"\033[1;33mCurrent Document:\033[0m {i+1}")
                print(each)
                print()
                
            print("\n\n")
            
            bot_response = response["answer"]
            print(f"\033[1;31mBot Response:\033[0m {bot_response}")
            logging.info(f"\n=== Bot Response ===\n{bot_response}\n{'='*50}\n")

            return bot_response
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        raise  # Re-raise the exception after logging
