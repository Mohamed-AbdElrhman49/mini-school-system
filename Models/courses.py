class Course:
    def __init__(self, name: str,id: int, teacher_name: str):
        self.__id = id
        self.__name = name
        self.__teacher = teacher_name

    @property
    def id(self):
        return self.__id
    @property
    def name(self):
        return self.__name
    @property
    def teacher(self):
        return self.__teacher
    
    def update_teacher(self,teacher): # Setter for __teacher
        self.__teacher = teacher
    
    def __str__(self):
        return f"The course's name: {self.__name}\nID:{self.__id}  with Mr.\\Mrs:{self.__teacher}"
    
    def __repr__(self):
        return f"course({self.__name}, ID:{self.__id})"
