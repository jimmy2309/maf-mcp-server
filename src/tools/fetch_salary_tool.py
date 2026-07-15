import json
from src.db.session import SessionLocal
from src.db.models.employee import Employee
from src.exceptions.custom_exceptions import DatabaseOperationError

def fetch_salary_by_department(department_name: str) -> str:
    """Fetches the salary data for all employees in a specific department."""
    db = SessionLocal()
    try:
        employees = db.query(Employee).filter(Employee.department == department_name).all()
        if not employees:
            return json.dumps({"error": f"No employees found for department {department_name}"})
        
        results = [{"name": emp.name, "salary": emp.salary} for emp in employees]
        return json.dumps({"department": department_name, "employees": results})
    except Exception as e:
        raise DatabaseOperationError(f"Error fetching data: {str(e)}")
    finally:
        db.close()
