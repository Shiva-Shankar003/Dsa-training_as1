def solve_eq(a,b,c):
    result=a**3+a**2*b+2*a**2*b+2*a*b**2+a*b**2+b**3
    return result
a=int(input("enter value of a:"))
b=int(input("enter value of b:"))
c=int(input("enter value of c:"))
print("required result",solve_eq(a,b,c))