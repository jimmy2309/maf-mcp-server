from sqlalchemy import Column, Integer, String, Float, Boolean
from .base import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    department = Column(String, index=True, nullable=False)
    salary = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)
