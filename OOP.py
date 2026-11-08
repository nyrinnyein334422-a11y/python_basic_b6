class Student :
    def _intit_(self,name): #self=keyword
     self.name = name

    def introduce(self): #method
     return f"I am {self.name}"

student = Student("Aung") #object create
print(student.introduce())


