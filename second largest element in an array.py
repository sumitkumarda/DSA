nums = [56,34,87,23,56,97,23,45,7,6,8045]
largest = float("-inf")
s_largest = float("-inf")
n = len(nums)
for i in range(0,n):
    largest = max(largest,nums[i])
for i in range(0,n):
    if nums[i] > s_largest and nums[i] != largest:
        s_largest = nums[i]
print("second largest:",s_largest)

#method2
nums = [45,76,12,56,78,23,67,89]
largest = float("-inf")
s_largest = float("-inf")
n = len(nums)
for i in range(0,n):
    if nums[i] > largest:
        s_largest = largest
        largest = nums[i]
    elif nums[i] > s_largest and nums[i] != largest:
        s_largest = nums[i]
print("s_largest:", s_largest)

