from Core.base import Person
from Core.enums import Roles
from Models.courses import Course

class Teachers(Person):
    def __init__(self, name: str, id: int):
        super().__init__(name)
        self.__id =id
        self.__courses=[]

    @property
    def id(self):
        return self.__id
    @property
    def courses(self):
        return self.__courses.copy()
    
    def get_role(self):
        return Roles.TEACHER.value
    
    def add_course(self, course: Course ):
        self.__courses.append(course)
    
    def __str__(self):
        return f"Mr.{self.name}\nhis ID:{self.id} courses: {self.courses}"
