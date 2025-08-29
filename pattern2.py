"""
pattern ( x = 6 , n = 4):

6^1 - 6^3 + 6^5 - 6^7 
"""

"""
Solution: 

"""

def pattern(x,n):
    total = 0
    flag = True
    exp = 1
    for i in range(1,n+1): # it would do until n
        if flag == True:
            total = total + (x**exp)
            exp += 2
            flag = False
        elif flag == False:
            total = total - (x**exp)
            exp = exp + 2
            flag = True
    print(total)
    print()


pattern(6,4)