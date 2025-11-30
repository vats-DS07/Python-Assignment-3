class student:
    def __init__(self,name,course,section):
        self.name = name
        self.course = course
        self.section = section
        print(f"Info of: {self.name}")
    def display(self):
        print(f"Name: {self.name},\nCourse: {self.course}, \nSection: {self.section}")


class demo:
    def __init__(self):
        self.status= "Active"
        print("object created")

# Default constructor
d=demo()
print(d.status)

#Parameterized constructor
s= student("VATS AGGARWAL","Python","A")
s.display()