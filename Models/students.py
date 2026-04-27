from Core.base import Person
from Core.enums import Roles
from Models.courses import Course


class Student(Person):
    def __init__(self, name: str, id: int):
        super().__init__(name=name)
        self.__id = id
        self.__courses = []

    @property
    def id(self):
        return self.__id
    @property
    def courses(self):
        return self.__courses
    
    def get_role(self):
        return Roles.STUDENT.value
    
    def get_courses(self):
        return self.__courses
    
    def add_course(self, course: Course):
        self.__courses.append(course)

    def __str__(self):
        return f"Student.{self.name}\nhis ID:{self.id} courses: {self.__courses}"