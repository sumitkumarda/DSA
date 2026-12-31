nums = [45,87,34,765,354,46,9765]
largest = nums[0]
n = len(nums)
for i in range(0,n):
    largest = max(largest,nums[i])
print("largest number:", largest)


#method2
nums = [45,87,34,765,354,46,9765]
largest = float("-inf")
n = len(nums)
for i in range(0,n):
    largest = max(largest,nums[i])
print("largest number:", largest)