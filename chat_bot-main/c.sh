#!/bin/bash

# Load environment variables from .env file
export $(grep -v '^#' .env | xargs)

# Container name
CONTAINER_NAME="starwarscontainer"


# Check if the container is running
if [ "$(docker ps -q -f name=$CONTAINER_NAME)" ]; then
    # Execute the Streamlit command inside the running container using the STREAMLIT_PORT environment variable
    docker exec -it $CONTAINER_NAME /bin/bash -c "streamlit run /app/app.py --server.port=$STREAMLIT_PORT"
else
    echo "Container $CONTAINER_NAME is not running."
fi
