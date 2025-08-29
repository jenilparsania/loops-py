"""
Q1. Create a function named divs, which will take two parameters n1 and
n2. Return the count of how many numbers from 1 to n1 are divisible by n2.

"""


def divs(n1:int, n2:int)->None:
    i = 1
    for i in range(1,n1,1):
        if i% n2==0:
            print(i, end=" ")
    print()    


divs(10,2)

# 1,2,4,6
def pattern(n:int):
    i = 1
    num = 1
    for i in range(i,n):
        print(num, end=" ")
        num = num * 2
    print()

pattern(5)


# 1 4 9 16 
def pattern2(n):
    i = 1
    num = 1
    for i in range(i,n+1):
        num = i * i
        print(num, end=" ")
        
    print()

pattern2(4)

        
