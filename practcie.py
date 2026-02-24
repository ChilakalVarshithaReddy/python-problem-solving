n=123456
print(len(str(n))) #finding the length of number by converting it to str we can find it
#finding length of the n=153  easy way .
n=153
c=0
temp=n
while n>0:
    r=n%10
    c+=1
    n=n//10
print(c)
print(n)
n=temp
print(n)
sum=0
while n>0:#153>0, 0>0 here loop get ended
    r=n%10 #3 ,5 
    p=r**c # here p=power 3**3=27,5**3=125,1**3=1
    sum=sum+p #0+27=27 ,updated sum=27+125=152,updated sum=152+1=153
    #sum+=p it is short cut
    n=n//10#n=15 ,n=1.5 using flour divison get n=1, n=0
print(sum)
if temp==sum: # here if we take n==sum we will get it is not a armstromg number and if we take temp==sum we get it as a arm strong number
    print("armstrong number")
else:
    print("it is not a arm strong number")
#strong number
#factorial number
n=145 #123
sum=0
temp=n
while n>0:#145>0,14>0
    r=n%10 #5, 4,1
    fact=1
    for i in range(1,r+1):#1 2 3 4 5 ,1 2 3 4
        fact*=i #fact=1*1=1,fact=1*2=2,fact=2*3=6, fact=6*4=24, fact=24*5=120,
    sum+=fact #sum=0+120, sum=120+24=144,sum=144+1=145
    n=n//10 #n=14.5 using floor division we get n=14,n=1,n=0.1 =0
    print(fact)
print(sum)
if temp==sum:
    print("it is strong number")
else:
    print("it is not a strong number")

#perfect number
n=28
sum_div=0
for i in range(1,n):
    if n%i==0:
        sum_div+=i
if sum_div==n:
    print("it is perfect number")
else:
    print("it is not a perfect number")

#using arrays 
import numpy as np
a1=np.array([1,2,3])
a2=np.array([4,5,6])
result=a1+a2
print(result)
# without importing package
a1=[1,2,3]
a2=[2,3,4]
result=[]
for i in range(len(a1)):
    result.append(a1[i]+a2[i])
print(result)
# perfect number
#a number is said to be perfect number if sum of factors of number is equal to the given number
#6+1+2+3=6
#palindrome 
n=121 
original=n# taking original to store n because after reverse the n value change so to store it we need to take the original
reverse=0# starting the reverse number from 0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
if original==reverse:
    print("it is the palindrome number")
else:
    print("it is not a palindrome number")
#perfect number
# n=28
# sum=0
# for i in range(1,n):# 1....28
#     if n%i==0:
#         sum+=i
#     print(sum)
# if n==sum:
#     print("perfect number")
# else:
#     print("it is not perfect number")
#harshad number
#A number is said to be a harshad number if the sum of its digits is perfectly divisible by the given number then it is known as harshad number
# n=18
# sum=1+8=9
# n/sum
# 18/9==0
# output:harshad number
n = 18
sum = 0
temp = n

while temp > 0:
    digit = temp % 10
    sum+= digit
    temp = temp // 10
if n % sum == 0:
    print("It is a Harshad number")
else:
    print("It is not a Harshad number")
#finging median in list
l=[2,4,6,8,1]
l.sort()
n=len(l)
if n%2==0:
    median= l[n//2]
else:
    first_value=l[n//2-1]
    second_value=l[n//2]
    median=(first_value+second_value)/2
print("the median value from the first:", median)