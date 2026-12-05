#Write an endpoint to calculate the area of a circle and insert the sno, radius and area in an in-memory table aoc till the radius is less than 10. Return the complete table.

from fastapi import FastAPI
import math

app = FastAPI()

aoc = []

@app.get("/aoc")
def calculate_circle(radius: float):

    if radius < 10:
        sno = len(aoc) + 1
        area = math.pi * radius ** 2

        aoc.append({
            "sno": sno,
            "radius": radius,
            "area": area
        })

        return {
            "message": "Record inserted successfully",
            "aoc": aoc
        }

    return {
        "message": "Radius must be less than 10",
        "aoc": aoc
    }