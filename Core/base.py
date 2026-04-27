# base.py file for the core module, which contains the base class Person that


from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name: str):
        self._name = name

    @property #Getter for the name attribute, to call name as a property instead of a method
    def name(self):
        return self._name
    
    @abstractmethod # For each subclass to implement, Student returns "Student", Teacher returns "Teacher"
    def get_role(self):
        pass

    def __str__(self):
        return f"{self.get_role()}({self._name})"