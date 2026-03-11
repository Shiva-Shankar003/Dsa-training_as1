def maxProduct(nums):
    max_prod = nums[0]
    for i in range(len(nums)):
        product=1
        for j in range(i,len(nums)):
            product=product*nums[j]
            max_prod=max(max_prod,product)
    return max_prod
nums = [2,3,-2,4]
print("maximum product of subarray is :",maxProduct(nums))

