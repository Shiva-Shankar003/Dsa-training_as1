sem=int(input("enter number of sems:"))
for i in range(sem):
    subjects=int(input("enter number of subjects:"))
    marks=[]
    for j in range (subjects) :
        n=int(input("enter marks:"))
        marks.append(n)
    for m in marks:
        if(m<0 or m>100):
            print("you have entered invalid value")
            break
    print("maximum marks in sem",i+1,"is",max(marks))