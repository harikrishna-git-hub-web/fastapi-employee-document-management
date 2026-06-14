from pydantic import BaseModel, EmailStr, Field


class EmployeeRequest(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    department: str = Field(min_length=2, max_length=100)


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str

    class Config:
        from_attributes = True


class DocumentResponse(BaseModel):
    id: int
    employee_id: int
    file_name: str
    s3_key: str
    file_type: str | None

    class Config:
        from_attributes = True