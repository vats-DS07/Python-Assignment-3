class Demo:
    def add (self, a,b,c,d=0):
        return a + b + c + d

class Parent:
    def greet(self):
        return "Hello from Parent"

class Child(Parent):
    def greet(self):
        return "Hello from Child"
    
# Overloading Example
demo = Demo()
print(f"Sum of 1,2,3 is : {demo.add(1, 2, 3)} ")

# Overriding Example
child=Child()
print(child.greet()) 

parent=Parent()
print(parent.greet())