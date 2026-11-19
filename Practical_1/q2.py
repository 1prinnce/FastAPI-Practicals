
from fastapi import FastAPI
import math

# Creating FastAPI application
app = FastAPI()

# GET endpoint with query parameter
@app.get("/circle")
def calculate_circle(radius: float):

    # Calculate area of circle
    area = math.pi * radius ** 2

    # Return result as JSON
    return {
        "radius": radius,
        "area": area
    }
