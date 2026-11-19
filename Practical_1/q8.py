
from fastapi import FastAPI
import math

# Create FastAPI application
app = FastAPI()

# Create an in-memory table
aoc = []

# GET endpoint to calculate and store circle area
@app.get("/aoc")
def calculate_circle(radius: float):

    # Calculate circle area
    area = math.pi * radius ** 2

    # Store radius and area in the aoc table
    aoc.append({
        "radius": radius,
        "area": area
    })

    # Return stored records
    return {
        "message": "Circle area stored successfully",
        "aoc": aoc
    }
