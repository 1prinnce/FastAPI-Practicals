
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# GET endpoint to calculate rectangle area
@app.get("/rectangle")
def calculate_rectangle(length: float, width: float):

    # Calculate area
    area = length * width

    # Return result as JSON
    return {
        "length": length,
        "width": width,
        "area": area
    }
