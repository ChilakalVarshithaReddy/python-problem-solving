#Problem 1 — Positive or Negative
#Take a number.
#Print whether it is:
#Positive
#Negative
#Zero

num=int(input("Enter number:"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("Zero")


#Problem 2 — Voting Eligibility
#Take age as input.
#Print:
#"Eligible to vote"
#"Not eligible"

age=16
if age>=18:
    print("Eligible to vote")
else:
    print("Not eligible")

#Problem 3 — Largest of Two Numbers
#Take two numbers.
#Print which number is larger.
a=20
b=16
if a>b:
    print("Larger")
else:
    print("Smaller")

#Problem 4 — Grade System
#Given marks:
#90+ → A
#70–89 → B
#50–69 → C
#below 50 → Fail
marks=int(input("Enter marks:"))
if marks>90:
    print("A")
elif marks>=70:
    print("B")
elif marks>=50:
    print("c")
else:
    print("Fail")

#Problem 5 — Nested if (Security Check)
#A user can enter only if:
#age ≥ 18
#has ID card
#Print access granted or denied

age=int(input("ente age:"))
has_idcard=input("does have an id card:")
if age>=18:
    if has_idcard == "Yes":
        print("Access granted")
    else:
        print("Access denied")
else:
    print("Access denied")

#Looping Statements Problems
#Problem 6 — Print Numbers
#Print numbers from 1 to 10 using a for loop
for i in range(10):
    print(i)

#Problem 7 — Sum of Numbers
#Find sum of numbers from 1 to 5
# Expected output: 15

sum=0
for i in range(1,6):
    sum=sum+i  
print(sum)

#Problem 8 — Multiplication Table
#Print table of 5
#Example:
#5 × 1 = 5
#5 × 2 = 10
for i in range(1,11):
    print("5 x ",i,"=", 5*i)

#Problem 9 — Countdown
#Print numbers from 10 to 1 using while loop
num=10
while num>=1:
    print(num)
    num-=1
#Problem 10 — Even Numbers
#Print all even numbers from 1 to 20
for i in range(1,21):
    if i%2==0:
        print(i)

#Problem 11 — Stop at 5
#Print numbers from 1 to 10
#Stop loop when number becomes 5
for i in range(1,11):
    if i==5:
        break
    print(i)

#Problem 12 — Skip 3
#Print numbers from 1 to 5
#Skip number 3
for i in range(1,6):
    if i==3:
        continue
    print(i)

#Problem 14 — Guessing Game (Interview Favorite)
#Keep printing numbers from 1
#Stop when number becomes 7
num=1
while True:
    print(num)
    if num==7:
        break
    num+=1

#Problem 13 — Empty Block
#Write an if statement with no code inside
#Use pass to avoid error
x=10
if x>5:
    pass

#Keep asking user for password
#If correct → print "Login successful"
#If wrong → try again
#Stop after 3 attempts

correct_password="lilly123"
attempts=0
while attempts<3:
    password=input("enter password:")

    if password==correct_password:
        print("Login successful")
        break
    else:
        print("try again")

        attempts +=1
        break
else:
    print("Account blocked")

