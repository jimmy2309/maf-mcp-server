import sys
from src.db.session import engine, SessionLocal
from src.db.models.base import Base
from src.db.models.employee import Employee

def seed_db():
    print("Creating tables in database (MCP Server)...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Seed Employees
    if db.query(Employee).count() == 0:
        print("Inserting dummy employee data...")
        dummy_data = [
            Employee(name="Alice Smith", department="IT", salary=95000.0),
            Employee(name="Bob Jones", department="IT", salary=85000.0),
            Employee(name="Charlie Brown", department="HR", salary=75000.0),
            Employee(name="Diana Prince", department="HR", salary=78000.0),
            Employee(name="Eve Davis", department="Sales", salary=60000.0),
            Employee(name="Frank Miller", department="Sales", salary=62000.0),
            Employee(name="Grace Hopper", department="IT", salary=120000.0),
        ]
        db.add_all(dummy_data)
        db.commit()
        print("Employees seeded successfully.")
    else:
        print("Employees already exist. Skipping.")

    db.close()

if __name__ == "__main__":
    seed_db()
