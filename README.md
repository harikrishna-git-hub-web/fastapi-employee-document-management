# FastAPI Employee Document Management System

## Overview

This project is a document management system built using FastAPI, PostgreSQL, AWS S3, AWS Lambda, and AWS CloudWatch.

The application allows users to manage employee records, upload employee documents to AWS S3, generate secure download links using presigned URLs, and automatically trigger AWS Lambda functions when files are uploaded.

---

## Tech Stack

* Python 3.12
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* AWS S3
* AWS Lambda
* AWS CloudWatch
* Boto3

---

## Features

### Employee Management

* Create Employee
* Get All Employees
* Get Employee By ID
* Update Employee
* Delete Employee

### Document Management

* Upload Documents to AWS S3
* Store File Metadata in PostgreSQL
* View Employee Documents
* Generate Presigned Download URLs
* Delete Documents from S3 and PostgreSQL

### AWS Integration

* S3 Object Storage
* S3 Event Notifications
* AWS Lambda Trigger on File Upload
* CloudWatch Logging

---

## Project Architecture

FastAPI API

↓

PostgreSQL (Employee Data & File Metadata)

↓

AWS S3 (File Storage)

↓

AWS Lambda (Triggered on Upload)

↓

AWS CloudWatch (Monitoring & Logs)

---

## Database Tables

### Employees

| Column     | Description         |
| ---------- | ------------------- |
| id         | Employee ID         |
| name       | Employee Name       |
| email      | Employee Email      |
| department | Employee Department |

### Employee Documents

| Column      | Description        |
| ----------- | ------------------ |
| id          | Document ID        |
| employee_id | Employee Reference |
| file_name   | Original File Name |
| s3_key      | S3 Object Path     |
| file_type   | Content Type       |
| uploaded_at | Upload Timestamp   |

---

## API Endpoints

### Employee APIs

#### Create Employee

POST /employees/

#### Get All Employees

GET /employees/

#### Get Employee By ID

GET /employees/{employee_id}

#### Update Employee

PUT /employees/{employee_id}

#### Delete Employee

DELETE /employees/{employee_id}

---

### Document APIs

#### Upload Document

POST /documents/employees/{employee_id}/upload

#### Get Employee Documents

GET /documents/employees/{employee_id}

#### Download Document

GET /documents/{document_id}/download

#### Delete Document

DELETE /documents/{document_id}

---

## AWS Workflow

1. User uploads a document through FastAPI.
2. FastAPI uploads the file to AWS S3.
3. File metadata is stored in PostgreSQL.
4. S3 triggers AWS Lambda using ObjectCreated events.
5. Lambda processes the event and writes logs.
6. CloudWatch stores Lambda logs for monitoring.

---

## Environment Variables

Create a `.env` file:

DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/dbname

AWS_ACCESS_KEY_ID=your_access_key

AWS_SECRET_ACCESS_KEY=your_secret_access_key

AWS_REGION=ap-south-1

AWS_BUCKET_NAME=your_bucket_name

---

## Installation

### Clone Repository

git clone <repository-url>

cd fastapi-employee-document-management

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Run Application

uvicorn main:app --reload

---

## Learning Outcomes

* FastAPI CRUD Development
* SQLAlchemy ORM
* PostgreSQL Integration
* Dependency Injection
* File Upload Handling
* AWS S3 Integration
* AWS Lambda Triggers
* CloudWatch Monitoring
* Presigned URL Generation
* REST API Design

---

## Future Enhancements

* JWT Authentication
* Role-Based Access Control (RBAC)
* Pagination
* Search and Filtering
* Docker Containerization
* CI/CD Pipeline
* Redis Caching
* Background Tasks

---

## Author

Harikrishna Kuruva

Python Backend Developer
