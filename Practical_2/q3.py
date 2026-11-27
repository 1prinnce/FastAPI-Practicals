from fastapi import FastAPI

app = FastAPI()

@app.get("/check")
def check(num: int):
    if num % 2 == 0:
        return {"message": "Number is Even"}
    else:
        return {"message": "Number is Odd"}