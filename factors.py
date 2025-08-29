def factors(num):
    for i in range(1,num+1):
        if num%i == 0:
            print(i, end=" ")

        
    print()

factors(20)

def isPrime(num:float)->None:
    temp = 0
    for i in range(2,num):
        if num % i == 0:
            temp += 1
        
    if temp == 0:
        print(f"{num} is a PRIME number")
    else:
        print(f"{num} is a COMPOSITE number")


isPrime(31)


def Primefactors(num):
    for i in range(1,num+1):
        if num%i == 0:
            #print(i, end=" ")
            count = 0
            for j in range(1,i+1):   # it is been always a problem not just i , write i+1
                if i % j==0:
                    count = count +1
            if count ==  2:
                print(f"Prime --> {i}")


        
    print()

Primefactors(20)


"""
def isPrime2(n: int) -> None:
    i = 1
    count = 0
    while i <= n:
        if n % i == 0:
            count += 1
        i += 1
    if count == 2:
        print("Prime")
    else:
        print("Not Prime")

"""