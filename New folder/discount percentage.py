n=int(input("enter number of items"))
min_dis=float('inf')
l=[]
for i in range(n):
    name=input("enter item name")
    price=int(input("enter price:"))
    dis=int(input("enter discount:"))
    discount=price*dis/100
    if(discount<min_dis):
        min_dis=discount
        l=[name]
    elif (discount==min_dis):
        l.append(name)
for p in l:
    print(p)
    