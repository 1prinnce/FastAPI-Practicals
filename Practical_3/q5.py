#Write an endpoint to return the numbers from 1 to 10 using both while loop and for loop

from fastapi import FastAPI

app = FastAPI()

@app.get("/numbers")
def get_numbers():

    while_numbers = []
    i = 1

    while i <= 10:
        while_numbers.append(i)
        i += 1

    for_numbers = []

    for i in range(1, 11):
        for_numbers.append(i)

    return {
        "while_loop": while_numbers,
        "for_loop": for_numbers
    }