#reverse right angled triangle
#n=4
#for i in range(n,0,-1):
   # print("* "   *i)

n = 4
for i in range(1,n + 1):
    print(" " * (n - i) + "*" * i)

#1 n=5(reverse triangle)
n=5
for i in range(1, n+1):
    print(" "*(n-i) + "*" " " *i)

#2 n=4
n = 4
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)
#3 n=4 reverse triangle
n=4
for i in range(1, n+1):
    print(" "*(n-i) + "*" " " *i)
#4 n=3 reverse pyramid
n=3
for i in range(n,0,-1):
    print(" " * (n-i)+ "* " * i)
#5 n=5
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j, end=" ")
    print()
#6 
n = 5

for i in range(1, n + 1):
    print(" " * (n - i), end="")   
    for j in range(1, i + 1):
        print(j, end="")          
    print()
#7 
n=5
for i in range(1,n+1):
    for j in range(i):
        print(chr(65+j),end="")
    print()
#8
n=5
for i in range(1,n+1):
    print(" "*(n-i),end="")
    for j in range(i):
        print(chr(65+j),end="")
    print()
