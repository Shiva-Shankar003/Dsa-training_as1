d=int(input("enter number of dealerships"))
for i in range(d):
    c=int(input("enter number of cars"))
    b=int(input("enter number of bikes"))
    tyres=c*4+b*2
    print("number of tyres in ship",i+1,":",tyres)