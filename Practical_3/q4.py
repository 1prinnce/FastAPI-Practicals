#Write an endpoint to return the numbers from 1 to 10 using a basic while True loop with break.

from fastapi import FastAPI

app = FastAPI()

@app.get("/numbers")
def get_numbers():
    i = 1
    numbers = []

    while True:
        numbers.append(i)

        if i == 10:
            break

        i += 1

    return {"numbers": numbers}