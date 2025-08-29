def factorial(num):
    total = 1
    for i in range(num,1,-1):
        print(f"i --> {i}") # this showed me the mistake I was making 
        total = total * i 
        print(total)
    print(f"{total}\n")



factorial(5)
    
