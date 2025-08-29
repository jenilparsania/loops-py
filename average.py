"""
Keep asking numbers from user until the user enters 0. Then display
the average of all numbers
"""

flag = 1
sum = 0
denominator = 0

while(flag == 1):
    num = int(input("Enter a number ( enter 0 to finish ): "))
    denominator = denominator + 1
    sum = sum + num

    if(num==0):
        flag = 0 # it would end the for loop 
        print(f"The average of the entered numbers is: {sum/(denominator-1)}")
    

        