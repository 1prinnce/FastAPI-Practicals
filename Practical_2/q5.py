from fastapi import FastAPI

app = FastAPI()

@app.get("/greatest")
def greatest(a: int, b: int, c: int):
    if a > b and a > c:
        return {"message": "A is Greatest"}
    elif b > a and b > c:
        return {"message": "B is Greatest"}
    else:
        return {"message": "C is Greatest"}