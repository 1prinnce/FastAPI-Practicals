#Write an endpoint to return the sum of the first 10 integers.

from fastapi import FastAPI

app = FastAPI()

@app.get("/sum")
def sum_numbers():
    total = sum(range(1, 11))
    return {"sum": total}