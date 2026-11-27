from fastapi import FastAPI

app = FastAPI()

@app.get("/day")
def day(choice: int):
    match choice:
        case 1:
            return {"message": "Monday"}
        case 2:
            return {"message": "Tuesday"}
        case 3:
            return {"message": "Wednesday"}
        case 4:
            return {"message": "Thursday"}
        case 5:
            return {"message": "Friday"}
        case 6:
            return {"message": "Saturday"}
        case 7:
            return {"message": "Sunday"}
        case _:
            return {"message": "Invalid Choice"}