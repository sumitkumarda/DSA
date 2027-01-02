nums = [3,5,8,9,2,3,6,4,7,5]
k = 5
n = len(nums)
k = k % n
nums[:] = nums[n-k:] + nums[:n-k]
print("rotated array:", nums)