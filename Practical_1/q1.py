from fastapi import FastAPI

# Creating FastAPI application
app = FastAPI()

# First GET endpoint
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

# Second GET endpoint
@app.get("/name")
def my_name():
    return {"name": "Prince Yadav"}