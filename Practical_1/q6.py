
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# In-memory list of employee dictionaries
employees = [
    {"id": 1, "name": "Rahul", "department": "IT"},
    {"id": 2, "name": "Priya", "department": "HR"},
    {"id": 3, "name": "Amit", "department": "Sales"},
    {"id": 4, "name": "Neha", "department": "IT"},
    {"id": 5, "name": "Rohan", "department": "Finance"}
]

# GET endpoint to count employees
@app.get("/employees/count")
def count_employees():

    # Calculate total employees
    total = len(employees)

    # Return total count as JSON
    return {
        "total_employees": total
    }
