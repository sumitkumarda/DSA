nums = [1,1,1,2,2,3,3,4,5,6,7,8,9]
n = len(nums)
freq_map = {}
for i in range(0,n):
    freq_map[nums[i]] = 0
j = 0
for k in freq_map:
    nums[j] = k
    j +=1
nums = nums[:j]
print(nums)
        


