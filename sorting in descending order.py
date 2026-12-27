def selection_sort(nums):
    n = len(nums)
    for i in range(0,n):
        max_ind = i
        for j in range(i+1,n):
            if nums[j] > nums[max_ind]:
                max_ind = j
        nums[max_ind],nums[i] = nums[i],nums[max_ind]
    return nums
nums = [6,8,3,9,1,5,2,6]
print(selection_sort(nums))
