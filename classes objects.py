#1. Class and Object
# Problem 1: Student Details
#Create a class Student with:
#name
#marks
#Create an object and print student details.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def display(self):
        print("Student name:",self.name)
        print("Student marks:",self.marks)
#creating object
s1=Student("akshu",95)
#calling the method
s1.display()

#Problem 2: Rectangle Area
#Create a class Rectangle with:
#length
#breadth
#Create a method to calculate area.
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
cal=Rectangle(4,6)
print("Area of rectangle:",cal.area())

#2. Constructor (__init__)
#Problem 3: Employee Salary
#Create a class Employee with:
#name
#salary
#Use constructor to initialize values and print them.
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def em(self):
        print("Name of employee:",self.name)
        print("Salary of employee:",self.salary)
e1=Employee("Abhi",350000)
e1.em()

#Problem 4: Circle
#Create a class Circle that:
#Takes radius in constructor
#Calculates area of circle
class Circle:
    def __init__(self,radius):
        self.radius=radius
       
    def area(self):
        return  3.14*self.radius*self.radius
c=Circle(5)  
print("Radius of circle is:",c.area())

#3. Methods
#Problem 5: Calculator
#Create a class Calculator with methods:
#add()
#subtract()
# multiply()
# divide()
# Call methods using object.
class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        return self.a+self.b
    def sub(self):
        return self.a-self.b
    def mult(self):
        return self.a*self.b
    def div(self):
        return self.a/self.b
cal=Calculator(10,6)
print("Addition:",cal.add())
print("Substraction:",cal.sub())
print("Multiplication:",cal.mult())
print("Division:",cal.div())

# Problem 6: Bank Account
# Create a class BankAccount with:
# deposit()
# withdraw()
# check_balance()
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")
    
    def check_balance(self):
        print("Current Balance:", self.balance)
account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)
account.check_balance()
        
# 4. Inheritance
#  Problem 7: Animal and Dog
# Create a parent class Animal with method sound()
# Create child class Dog that inherits from Animal.
class Animal:
    def sound(self):
        print("meow and meow")
class Dog(Animal):
    def bark(self):
        print("bow bow")
d=Dog()
d.sound()
d.bark()

# Problem 8: Person and Student
# Create class Person with name and age.
# Create class Student that inherits Person and adds marks.
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def Person_display(self):
        print("Name:",self.name)
        print("age:",self.age)
class Student(Person):
    def __init__(self,name,age,marks):
        super().__init__(name, age)
        self.marks = marks
    def Student_display(self):
        print("marks obtained:",self.marks)
s1=Student("Ravi",12,90)
s1.Person_display()
s1.Student_display()

# Polymorphism
# Problem 9: Shape Area
# Create two classes:
# Circle
# Rectangle
# Both should have method area() but calculate differently
class Circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius*self.radius
class Rectange:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
c=Circle(4)
r=Rectangle(3,6)
print("Area of Circle is:", c.area())
print("Area of Rectangle is:", r.area())
