i=1
while i<=10:
    print(i,end=" ")
    i+=1
print() # print an empty line

print("The result of an empty line")

"""
Create a function named multiplicationTable that takes an integer
num as an argument. Print the multiplication table of that number up to 10
numbers.

"""

def multiplicationTable(num:int)->None:
    i=1 #would have to include that 
    while(i<=9):
        ans = num*(i)
        print(f"{num} x {i} = {ans}")
        i+=1


multiplicationTable(9)
