class Student:
    def __init__(self, name , age):
        self.name = name 
        self.age = age


student = Student("ronaldo", 40)
student2 = Student("messi", 38)


print("the name of the student", student.name)
print("the age of the student", student.age)
print("the name of the student2", student2.name)
print("the name of the student2", student2.age)
