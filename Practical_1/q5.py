
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# GET endpoint to read user message
@app.get("/message")
def read_message(message: str):

    # Return the message as JSON
    return {
        "message": message
    }
