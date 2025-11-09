from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import DepartmentCreate, DepartmentResponse, DepartmentUpdate
from app.view import Department

# ✅ Define router (not FastAPI)
router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)

# ✅ Get all departments
@router.get("/", response_model=List[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    departments = db.query(Department).all()
    return departments

# ✅ Get department by ID
@router.get("/{dept_id}", response_model=DepartmentResponse)
def get_department_by_id(dept_id: int, db: Session = Depends(get_db)):
    department = db.query(Department).filter(Department.Id == dept_id).first()
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return department

# ✅ Get departments by manager ID
@router.get("/manager/{manager_id}", response_model=List[DepartmentResponse])
def get_departments_by_manager(manager_id: int, db: Session = Depends(get_db)):
    departments = db.query(Department).filter(Department.Manager_Id == manager_id).all()
    if not departments:
        raise HTTPException(status_code=404, detail="No departments found for this manager")
    return departments

# ✅ Create a new department
@router.post("/", response_model=DepartmentResponse)
def create_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    exist_dept = db.query(Department).filter(Department.Id == department.Id).first()
    if exist_dept:
        raise HTTPException(status_code=400, detail="Department already exists")

    new_department = Department(
        id=department.Id,
        name=department.Name,
        manager_id=department.Manager_Id,
        role=department.Role
    )
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department

# ✅ Update department
@router.put("/{dept_id}", response_model=DepartmentResponse)
def update_department(dept_id: int, department: DepartmentUpdate, db: Session = Depends(get_db)):
    db_department = db.query(Department).filter(Department.Id == dept_id).first()
    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    if department.Name is not None:
        db_department.Name = department.Name
    if department.Manager_Id is not None:
        db_department.Manager_Id = department.Manager_Id
    if department.Role is not None:
        db_department.Role = department.Role

    db.commit()
    db.refresh(db_department)
    return db_department

# ✅ Delete department
@router.delete("/{dept_id}", response_model=DepartmentResponse)
def delete_department(dept_id: int, db: Session = Depends(get_db)):
    deleted_department = db.query(Department).filter(Department.Id == dept_id).first()
    if deleted_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    db.delete(deleted_department)
    db.commit()
    return deleted_department
