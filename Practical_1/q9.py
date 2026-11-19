
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# In-memory employee list
employees = [
    {"emp_no": 101, "name": "Rahul", "job": "Manager", "deptno": 10},
    {"emp_no": 102, "name": "Priya", "job": "Developer", "deptno": 10},
    {"emp_no": 103, "name": "Amit", "job": "Manager", "deptno": 20},
    {"emp_no": 104, "name": "Neha", "job": "Manager", "deptno": 10},
    {"emp_no": 105, "name": "Rohan", "job": "Analyst", "deptno": 20},
    {"emp_no": 106, "name": "Karan", "job": "Clerk", "deptno": 10}
]

# GET endpoint to count Managers in department 10
@app.get("/employees/manager-count")
def count_managers():

    # Initialize count
    count = 0

    # Check every employee
    for employee in employees:

        # Check both conditions
        if employee["job"] == "Manager" and employee["deptno"] == 10:
            count += 1

    # Return total count
    return {
        "department": 10,
        "job": "Manager",
        "total_managers": count
    }
