n = int(input("enter size of array:"))
arr = list(map(int, input("enter elements:").split()))

freq = {}

for num in arr:
    freq[num] = freq.get(num, 0) + 1

for key in sorted(freq):
    print(f"{key} occurs {freq[key]} times")