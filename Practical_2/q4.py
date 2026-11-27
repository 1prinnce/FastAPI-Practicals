from fastapi import FastAPI

app = FastAPI()

@app.get("/check")
def check(char: str):
    if char.lower() in "aeiou":
        return {"message": "Character is a Vowel"}
    else:
        return {"message": "Character is not a Vowel"}