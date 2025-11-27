from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_instructors(db: Session):

    query = db.query(models.Instructors)

    instructors_all = query.all()
    instructors_all = (
        [new_data.to_dict() for new_data in instructors_all]
        if instructors_all
        else instructors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_all": instructors_all},
    }
    return res


async def post_instructors(db: Session, raw_data: schemas.PostInstructors):
    user_id: int = raw_data.user_id
    department_id: int = raw_data.department_id
    employee_id: str = raw_data.employee_id
    office_location: str = raw_data.office_location
    hire_date: datetime.date = convert_to_datetime(raw_data.hire_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "hire_date": hire_date,
        "created_at": created_at,
        "updated_at": updated_at,
        "employee_id": employee_id,
        "department_id": department_id,
        "office_location": office_location,
    }
    new_instructors = models.Instructors(**record_to_be_added)
    db.add(new_instructors)
    db.commit()
    db.refresh(new_instructors)
    instructors_inserted_record = new_instructors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_inserted_record": instructors_inserted_record},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_code: str = raw_data.course_code
    title: str = raw_data.title
    description: str = raw_data.description
    credits: float = raw_data.credits
    department_id: int = raw_data.department_id
    instructor_id: int = raw_data.instructor_id
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "title": title,
        "credits": credits,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "course_code": course_code,
        "description": description,
        "department_id": department_id,
        "instructor_id": instructor_id,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def get_departments(db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_all": departments_all},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    student_code: str = raw_data.student_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth: datetime.date = raw_data.date_of_birth
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    major_department_id: int = raw_data.major_department_id
    enrollment_status: str = raw_data.enrollment_status
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    is_deleted: int = raw_data.is_deleted
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "address": address,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "student_code": student_code,
        "date_of_birth": date_of_birth,
        "enrollment_date": enrollment_date,
        "enrollment_status": enrollment_status,
        "major_department_id": major_department_id,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_instructors_id(db: Session, raw_data: schemas.PutInstructorsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    department_id: int = raw_data.department_id
    employee_id: str = raw_data.employee_id
    office_location: str = raw_data.office_location
    hire_date: datetime.date = convert_to_datetime(raw_data.hire_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))
    instructors_edited_record = query.first()

    if instructors_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "hire_date": hire_date,
            "created_at": created_at,
            "updated_at": updated_at,
            "employee_id": employee_id,
            "department_id": department_id,
            "office_location": office_location,
        }.items():
            setattr(instructors_edited_record, key, value)

        db.commit()
        db.refresh(instructors_edited_record)

        instructors_edited_record = (
            instructors_edited_record.to_dict()
            if hasattr(instructors_edited_record, "to_dict")
            else vars(instructors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_edited_record": instructors_edited_record},
    }
    return res


async def delete_instructors_id(db: Session, id: int):

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        instructors_deleted = record_to_delete.to_dict()
    else:
        instructors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_deleted": instructors_deleted},
    }
    return res


async def get_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_one": departments_one},
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    name: str = raw_data.name
    head_user_id: int = raw_data.head_user_id
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "head_user_id": head_user_id,
    }
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res


async def put_departments_id(db: Session, raw_data: schemas.PutDepartmentsId):
    id: int = raw_data.id
    name: str = raw_data.name
    head_user_id: int = raw_data.head_user_id
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "head_user_id": head_user_id,
        }.items():
            setattr(departments_edited_record, key, value)

        db.commit()
        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_edited_record": departments_edited_record},
    }
    return res


async def delete_departments_id(db: Session, id: int):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_deleted": departments_deleted},
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    student_code: str = raw_data.student_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth: datetime.date = raw_data.date_of_birth
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    major_department_id: int = raw_data.major_department_id
    enrollment_status: str = raw_data.enrollment_status
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    is_deleted: int = raw_data.is_deleted
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "address": address,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "student_code": student_code,
            "date_of_birth": date_of_birth,
            "enrollment_date": enrollment_date,
            "enrollment_status": enrollment_status,
            "major_department_id": major_department_id,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    completion_status: str = raw_data.completion_status
    final_grade: str = raw_data.final_grade
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "course_id": course_id,
        "created_at": created_at,
        "student_id": student_id,
        "updated_at": updated_at,
        "final_grade": final_grade,
        "enrollment_date": enrollment_date,
        "completion_status": completion_status,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def put_enrollments_id(db: Session, raw_data: schemas.PutEnrollmentsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    completion_status: str = raw_data.completion_status
    final_grade: str = raw_data.final_grade
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "created_at": created_at,
            "student_id": student_id,
            "updated_at": updated_at,
            "final_grade": final_grade,
            "enrollment_date": enrollment_date,
            "completion_status": completion_status,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def delete_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_instructors_id(db: Session, id: int):

    query = db.query(models.Instructors)
    query = query.filter(and_(models.Instructors.id == id))

    instructors_one = query.first()

    instructors_one = (
        (
            instructors_one.to_dict()
            if hasattr(instructors_one, "to_dict")
            else vars(instructors_one)
        )
        if instructors_one
        else instructors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructors_one": instructors_one},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    course_code: str = raw_data.course_code
    title: str = raw_data.title
    description: str = raw_data.description
    credits: float = raw_data.credits
    department_id: int = raw_data.department_id
    instructor_id: int = raw_data.instructor_id
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "credits": credits,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "course_code": course_code,
            "description": description,
            "department_id": department_id,
            "instructor_id": instructor_id,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def get_grades(db: Session):

    query = db.query(models.Grades)

    grades_all = query.all()
    grades_all = (
        [new_data.to_dict() for new_data in grades_all] if grades_all else grades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_all": grades_all},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_grades_id(db: Session, raw_data: schemas.PutGradesId):
    id: int = raw_data.id
    enrollment_id: int = raw_data.enrollment_id
    assessment_type: str = raw_data.assessment_type
    score: float = raw_data.score
    max_score: float = raw_data.max_score
    weight: float = raw_data.weight
    date_recorded: str = raw_data.date_recorded
    recorded_by_user_id: int = raw_data.recorded_by_user_id
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))
    grades_edited_record = query.first()

    if grades_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "score": score,
            "weight": weight,
            "max_score": max_score,
            "created_at": created_at,
            "updated_at": updated_at,
            "date_recorded": date_recorded,
            "enrollment_id": enrollment_id,
            "assessment_type": assessment_type,
            "recorded_by_user_id": recorded_by_user_id,
        }.items():
            setattr(grades_edited_record, key, value)

        db.commit()
        db.refresh(grades_edited_record)

        grades_edited_record = (
            grades_edited_record.to_dict()
            if hasattr(grades_edited_record, "to_dict")
            else vars(grades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_edited_record": grades_edited_record},
    }
    return res


async def delete_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        grades_deleted = record_to_delete.to_dict()
    else:
        grades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_deleted": grades_deleted},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "username": username,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "username": username,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    grades_one = query.first()

    grades_one = (
        (grades_one.to_dict() if hasattr(grades_one, "to_dict") else vars(grades_one))
        if grades_one
        else grades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_one": grades_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_grades(db: Session, raw_data: schemas.PostGrades):
    enrollment_id: int = raw_data.enrollment_id
    assessment_type: str = raw_data.assessment_type
    score: float = raw_data.score
    max_score: float = raw_data.max_score
    weight: float = raw_data.weight
    date_recorded: str = raw_data.date_recorded
    recorded_by_user_id: int = raw_data.recorded_by_user_id
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "notes": notes,
        "score": score,
        "weight": weight,
        "max_score": max_score,
        "created_at": created_at,
        "updated_at": updated_at,
        "date_recorded": date_recorded,
        "enrollment_id": enrollment_id,
        "assessment_type": assessment_type,
        "recorded_by_user_id": recorded_by_user_id,
    }
    new_grades = models.Grades(**record_to_be_added)
    db.add(new_grades)
    db.commit()
    db.refresh(new_grades)
    grades_inserted_record = new_grades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_inserted_record": grades_inserted_record},
    }
    return res


async def get_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res
