arr = [1,2,4,7,7,5]

arr = list(set(arr))

if len(arr) < 2:
    print("Second Smallest :", arr[-1])
    print("Second Largest :", arr[-1])
else:
    arr.sort()
    print("Second Smallest :", arr[1])
    print("Second Largest :", arr[-2])