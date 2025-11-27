from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Departments(Base):
    __tablename__ = 'departments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    head_user_id = Column(Integer, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Instructors(Base):
    __tablename__ = 'instructors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    department_id = Column(Integer, primary_key=False )
    employee_id = Column(String, primary_key=False )
    office_location = Column(String, primary_key=False )
    hire_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Students(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True )
    student_code = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    date_of_birth = Column(Date, primary_key=False )
    email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    major_department_id = Column(Integer, primary_key=False )
    enrollment_status = Column(String, primary_key=False )
    enrollment_date = Column(Date, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Courses(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    course_code = Column(String, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    credits = Column(Float, primary_key=False )
    department_id = Column(Integer, primary_key=False )
    instructor_id = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Enrollments(Base):
    __tablename__ = 'enrollments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    student_id = Column(Integer, primary_key=False )
    course_id = Column(Integer, primary_key=False )
    enrollment_date = Column(Date, primary_key=False )
    completion_status = Column(String, primary_key=False )
    final_grade = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Grades(Base):
    __tablename__ = 'grades'
    id = Column(Integer, primary_key=True, autoincrement=True )
    enrollment_id = Column(Integer, primary_key=False )
    assessment_type = Column(String, primary_key=False )
    score = Column(Float, primary_key=False )
    max_score = Column(Float, primary_key=False )
    weight = Column(Float, primary_key=False )
    date_recorded = Column(DateTime, primary_key=False )
    recorded_by_user_id = Column(Integer, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


