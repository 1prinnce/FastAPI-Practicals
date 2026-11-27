from fastapi import FastAPI

app = FastAPI()

@app.get("/check")
def check_num(num: int):
    if num > 100:
        return {"message": "Number is greater than 100"}
    else:
        return {"message": "Number is not greater than 100"}