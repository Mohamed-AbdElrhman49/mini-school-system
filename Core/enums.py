# This file defines the enumerations for user roles and subjects in the application, to avoid type errors and ensure consistency across the codebase.

from enum import Enum

class Roles(Enum):
    STUDENT = "student"
    TEACHER = "teacher"

class Subject(Enum):
    MATH = "math"
    PHYSICS = "physics"
    PROGRAMMING = "programming"