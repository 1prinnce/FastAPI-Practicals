
from fastapi import FastAPI, HTTPException

# Create FastAPI application
app = FastAPI()

# In-memory employee list
employees = [
    {"emp_no": 101, "name": "Rahul", "job": "Developer"},
    {"emp_no": 102, "name": "Priya", "job": "Manager"},
    {"emp_no": 103, "name": "Amit", "job": "Analyst"},
    {"emp_no": 104, "name": "Neha", "job": "Designer"},
    {"emp_no": 105, "name": "Rohan", "job": "Accountant"}
]

# GET endpoint with path parameter
@app.get("/employees/{employee_no}")
def get_employee(employee_no: int):

    # Search for employee
    for employee in employees:
        if employee["emp_no"] == employee_no:

            # Return employee name and job
            return {
                "name": employee["name"],
                "job": employee["job"]
            }

    # If employee is not found
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
