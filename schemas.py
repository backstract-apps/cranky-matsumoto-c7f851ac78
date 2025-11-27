from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Departments(BaseModel):
    name: Optional[str]=None
    head_user_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadDepartments(BaseModel):
    name: Optional[str]=None
    head_user_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Instructors(BaseModel):
    user_id: Optional[int]=None
    department_id: Optional[int]=None
    employee_id: Optional[str]=None
    office_location: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadInstructors(BaseModel):
    user_id: Optional[int]=None
    department_id: Optional[int]=None
    employee_id: Optional[str]=None
    office_location: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    student_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    major_department_id: Optional[int]=None
    enrollment_status: Optional[str]=None
    enrollment_date: Optional[datetime.date]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadStudents(BaseModel):
    student_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    major_department_id: Optional[int]=None
    enrollment_status: Optional[str]=None
    enrollment_date: Optional[datetime.date]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_code: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    department_id: Optional[int]=None
    instructor_id: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCourses(BaseModel):
    course_code: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    department_id: Optional[int]=None
    instructor_id: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    completion_status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    completion_status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    assessment_type: Optional[str]=None
    score: Optional[float]=None
    max_score: Optional[float]=None
    weight: Optional[float]=None
    date_recorded: Optional[Any]=None
    recorded_by_user_id: Optional[int]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assessment_type: Optional[str]=None
    score: Optional[float]=None
    max_score: Optional[float]=None
    weight: Optional[float]=None
    date_recorded: Optional[Any]=None
    recorded_by_user_id: Optional[int]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostInstructors(BaseModel):
    user_id: Optional[int]=None
    department_id: Optional[int]=None
    employee_id: Optional[str]=None
    office_location: Optional[str]=None
    hire_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_code: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    department_id: Optional[int]=None
    instructor_id: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    student_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[Any]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    major_department_id: Optional[int]=None
    enrollment_status: Optional[str]=None
    enrollment_date: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInstructorsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    department_id: Optional[int]=None
    employee_id: Optional[str]=None
    office_location: Optional[str]=None
    hire_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None
    head_user_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDepartmentsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    head_user_id: Optional[int]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    student_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    date_of_birth: Optional[Any]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    major_department_id: Optional[int]=None
    enrollment_status: Optional[str]=None
    enrollment_date: Optional[Any]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    completion_status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    completion_status: Optional[str]=None
    final_grade: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    course_code: Optional[str]=None
    title: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    department_id: Optional[int]=None
    instructor_id: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutGradesId(BaseModel):
    id: Optional[int]=None
    enrollment_id: Optional[int]=None
    assessment_type: Optional[str]=None
    score: Optional[Any]=None
    max_score: Optional[Any]=None
    weight: Optional[Any]=None
    date_recorded: Optional[str]=None
    recorded_by_user_id: Optional[int]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assessment_type: Optional[str]=None
    score: Optional[Any]=None
    max_score: Optional[Any]=None
    weight: Optional[Any]=None
    date_recorded: Optional[str]=None
    recorded_by_user_id: Optional[int]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteInstructorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_instructors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDepartmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_departments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInstructorsIdQueryParams(BaseModel):
    """Query parameter validation for get_instructors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGradesIdQueryParams(BaseModel):
    """Query parameter validation for delete_grades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGradesIdQueryParams(BaseModel):
    """Query parameter validation for get_grades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
