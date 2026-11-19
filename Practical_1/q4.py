
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# GET endpoint to calculate square area
@app.get("/square")
def calculate_square(side: float):

    # Calculate area of square
    area = side * side

    # Return result as JSON
    return {
        "side": side,
        "area": area
    }
