# Service layer to manage the school system, including students, teachers, and courses.

from Models.courses import Course
from Models.students import Student
from Models.teachers import Teachers

class School:
    def __init__(self): # Storing students, teachers, and courses in lists for easy management like a RAM.
        self.students = []
        self.teachers = []
        self.courses = []

    def add_student(self, name: str, id:int): #Create a student and add it to the students list
        self.students.append(Student( name, id))
        print("Adding success")

    def add_teacher(self,name: str,id: int): #Create a teacher and add it to the teachers list
        self.teachers.append(Teachers(name, id))
        print("Adding success")

    def create_course(self,name: str, id: int, teacher_name: str): 
        self.courses.append(Course(name,id,teacher_name))
        print("Adding success")

    def find_student_by_id(self, id: int):
        for s in self.students:
            if s.id == id:
                return s
        return None
    
    def find_teacher_by_id(self, id: int):
        for t in self.teachers:
            if t.id == id:
                return t
        return None
    
    def assign_teacher_to_course(self, course_id: int, teacher_id: str):
        teacher = self.find_teacher_by_id(teacher_id)
        if teacher is None:
            print(f"Teacher with ID {teacher_id} not found.")
            return
        
        for c in self.courses:
            if c.id == course_id:
                c.update_teacher(teacher.name)
                teacher.add_course(c)
                print(f"Assigned {teacher.name} to course {c.name}.")
                return
        
        print(f"Course with ID {course_id} not found.")


    
    def enroll_students(self,studentID: int, courseID: int):
        for s in self.students:
            if studentID == s.id:
                for c in self.courses:
                    if c.id == courseID:
                        s.add_course(c)


    def showAll(self):
        print("========Students========")
        for s in self.students:
            print(s)
        print("========Teachers========")
        for t in self.teachers:
            print(t)
        print("========Courses=========")
        for c in self.courses:
            print(c)

    