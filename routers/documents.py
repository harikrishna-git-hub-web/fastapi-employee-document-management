from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    status
)

from sqlalchemy.orm import Session

from database import get_db
from models import Employee, EmployeeDocument
from schemas import DocumentResponse

from s3_service import (
    upload_file_to_s3,
    generate_presigned_url,
    delete_file_from_s3
)

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

db_dependency = Annotated[Session, Depends(get_db)]


@router.post(
    "/employees/{employee_id}/upload",
    status_code=status.HTTP_201_CREATED,
    response_model=DocumentResponse
)
async def upload_employee_document(
    employee_id: int,
    db: db_dependency,
    file: UploadFile = File(...)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    s3_key = upload_file_to_s3(
        file=file,
        employee_id=employee_id
    )

    document = EmployeeDocument(
        employee_id=employee_id,
        file_name=file.filename,
        s3_key=s3_key,
        file_type=file.content_type
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document


@router.get(
    "/employees/{employee_id}",
    response_model=list[DocumentResponse]
)
async def get_employee_documents(
    employee_id: int,
    db: db_dependency
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return db.query(EmployeeDocument).filter(
        EmployeeDocument.employee_id == employee_id
    ).all()


@router.get("/{document_id}/download")
async def download_document(
    document_id: int,
    db: db_dependency
):

    document = db.query(EmployeeDocument).filter(
        EmployeeDocument.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    download_url = generate_presigned_url(
        document.s3_key
    )

    return {
        "file_name": document.file_name,
        "download_url": download_url
    }


@router.delete(
    "/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_document(
    document_id: int,
    db: db_dependency
):

    document = db.query(EmployeeDocument).filter(
        EmployeeDocument.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    delete_file_from_s3(document.s3_key)

    db.delete(document)
    db.commit()