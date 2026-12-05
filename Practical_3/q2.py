#Write an endpoint to return the sum of the first 10 integers.

from fastapi import FastAPI

app = FastAPI()

@app.get("/sum")
def sum_numbers():
    total = 0
    for i in range(1, 11):
        total = total + i

    return {"sum": total}