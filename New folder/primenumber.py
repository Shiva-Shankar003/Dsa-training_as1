import math
def isprime(n):
    if(n<=1):
        return False
    for i in range(2,int(math.sqrt(n))+1):
        if(n%i==0):
            return False
        else:
            return True

num=29
if isprime(num):
    print(num,"is prime number")
else:
    print("non-prime")