from sqlalchemy.orm import Session
from schema import DepartmentCreate, EmployeeCreate
from model import Department, Employee
from fastapi import HTTPException, status

def create_department(
    data: DepartmentCreate,
    db: Session
):
    department = Department(
        name=data.name,
        status=data.status,
        max_employees=data.max_employees
    )
    db.add(department)
    db.commit()
    db.refresh(department)

    return department

def get_department_detail(
    department_id: int,
    db: Session
):
    department = (
        db.query(Department)
        .filter(Department.id == department_id)
        .first()
    )

    if department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phòng ban không tồn tại"
        )

    return department



def create_employee(
    data: EmployeeCreate,
    db: Session
):
    department = (
        db.query(Department)
        .filter(Department.id == data.department_id)
        .first()
    )
    current_count = (
        db.query(Employee)
        .filter(Employee.department_id == data.department_id)
        .count()
    )

    duplicate_employee = (
        db.query(Employee)
        .filter(
            Employee.employee_code == data.employee_code
        )
        .first()
    )
    if department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy mã phòng ban phù hợp"
        )
    
    
    if str(department.status) == "INACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phòng ban đã ngừng hoạt động"
        )

    if current_count >= department.max_employees:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phòng ban đã đủ nhân viên"
        )

    if duplicate_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã nhân viên đã tồn tại"
        )

    employee = Employee(
        employee_code=data.employee_code,
        full_name=data.full_name,
        department_id=data.department_id
    )

    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee