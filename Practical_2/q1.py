from fastapi import FastAPI
app = FastAPI()

@app.get("/owner")
def owner(name: str):
    match name.upper():
        case "SYS":
            return {"message": "The Owner is SYS"}
        case "SYSTEM":
            return {"message": "The owner is SYSTEM"}
        case "HR":
            return {"message": "The owner is HR"}
        case "SCOTT":
            return {"message": "The owner is SCott"}
        case _:
            return {"message": "invalid choice"}