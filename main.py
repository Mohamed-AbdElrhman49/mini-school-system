# Main code for testing 

from Service.school import School


school = School()

school.add_student("ahmed",1)
school.add_student("mohamed",2)
school.add_student("zaki",3)

school.add_teacher("tamer",1)
school.add_teacher("saad",2)

school.create_course("Math",1,"Tamer")
school.create_course("Physics",2,"saad")

school.assign_teacher_to_course(1,1)
school.assign_teacher_to_course(2,2)

school.enroll_students(1,1)
school.enroll_students(2,1)
school.enroll_students(3,2)

school.showAll()
