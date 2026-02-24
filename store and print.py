#Problem 1: Store and Print
#Create variables to store:

#your age (int)

#your height (float)

#your name (string)

#are you a student? (boolean)

age=42
height=5.4
name="riya"
is_student=False
print(age)
print(height)
print(name)
print(is_student)

# Problem 2: Type Check
#Create one variable of each data type:
#int, float, string, boolean

a=10
print(a,type(a))
b=23.4
print(b,type(b))
c="hello"
print(c,type(c))
d=True
print(d,type(d))

#Problem 3: Area of Rectangle
#Given:
#length = 10
#breadth = 5
#Find and print the area.

length=10
breadth=5
area=length*breadth
print("area:",+area)

#problem 6: Voting Eligibility
#Given:
#age = 17
# Check if age is greater than or equal to 18
#Print True or False.

age=17
if age>=18:
    print("True")
else:
    print("False")


    product=0
    for i in range(1,10):
        product=product*i
        print("Product",+product)