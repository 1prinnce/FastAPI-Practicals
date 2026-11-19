
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# In-memory employee list
employees = [
    {"emp_no": 101, "name": "Rahul", "salary": 30000},
    {"emp_no": 102, "name": "Priya", "salary": 40000},
    {"emp_no": 103, "name": "Amit", "salary": 35000},
    {"emp_no": 104, "name": "Neha", "salary": 50000}
]

# GET endpoint to calculate total salary
@app.get("/employees/total-salary")
def total_salary():

    # Initialize total salary
    total = 0

    # Add salary of every employee
    for employee in employees:
        total = total + employee["salary"]

    # Return total salary as JSON
    return {
        "total_employees": len(employees),
        "total_salary": total
    }
