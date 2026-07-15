from fastapi import FastAPI, status
from schema import DepartmentDetailResponse, EmployeeResponse, EmployeeCreate, DepartmentCreate
from database import Base, engine, database
from service import create_department, get_department_detail, create_employee


app = FastAPI(
    title="Department Employee API"
)

Base.metadata.create_all(bind=engine)

@app.post("/departments",status_code=status.HTTP_201_CREATED)
def create_dep(data: DepartmentCreate, db: database):
    return create_department(data, db)


@app.get(
    "/departments/{department_id}",
    response_model=DepartmentDetailResponse
)
def get_detail(department_id: int, db :database):
    return get_department_detail(department_id, db)

@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employ(data: EmployeeCreate, db: database):
    return create_employee(data, db)