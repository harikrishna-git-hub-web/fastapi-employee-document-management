import os
import uuid
import boto3
from dotenv import load_dotenv
from botocore.config import Config
from botocore.exceptions import ClientError
from fastapi import HTTPException, status, UploadFile

load_dotenv()

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_REGION")
AWS_BUCKET_NAME = os.getenv("AWS_BUCKET_NAME")

s3_client = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION,
    endpoint_url=f"https://s3.{AWS_REGION}.amazonaws.com",
    config=Config(signature_version="s3v4")
)


def upload_file_to_s3(file: UploadFile, employee_id: int) -> str:
    try:
        unique_file_name = f"{uuid.uuid4()}_{file.filename}"
        s3_key = f"employees/{employee_id}/documents/{unique_file_name}"

        s3_client.upload_fileobj(
            file.file,
            AWS_BUCKET_NAME,
            s3_key,
            ExtraArgs={"ContentType": file.content_type}
        )

        return s3_key

    except ClientError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="File upload to S3 failed"
        )


def generate_presigned_url(s3_key: str) -> str:
    try:
        return s3_client.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": AWS_BUCKET_NAME,
                "Key": s3_key
            },
            ExpiresIn=3600
        )

    except ClientError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not generate download URL"
        )


def delete_file_from_s3(s3_key: str):
    try:
        s3_client.delete_object(
            Bucket=AWS_BUCKET_NAME,
            Key=s3_key
        )

    except ClientError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="File delete from S3 failed"
        )