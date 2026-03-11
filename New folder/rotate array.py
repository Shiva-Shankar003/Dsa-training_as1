nums = list(map(int,input("enter elemnts of array:").split()))
k = int(input("enter number of steps for rotation:"))

k = k % len(nums)

nums[:] = nums[-k:] + nums[:-k]

print(nums)