#!/bin/bash

# entrypoint.sh
# Check the input parameter to decide which script to run
case "$MODE" in
    "rag")
        echo "Running rag.py:"
        python3 rag.py
        ;;
    "api")
        echo "Running chatbot_flask_api.py:"
        python3 chatbot_flask_api.py
        ;; 
    "init")
        echo "Running rag.py:"
        python3 rag.py
        echo "Running chatbot_flask_api.py:"
        python3 chatbot_flask_api.py
        ;;   
    *)
        echo "No specific script requested, running rag.py by default:"
        python3 rag.py
        ;;
esac