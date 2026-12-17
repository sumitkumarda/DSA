def selection_sort(nums):
    n = len(nums)
    for i in range(0,n):
        mini_ind = 1
        for j in range(i+1, n):
            if nums[j] < nums[mini_ind]:
                mini_ind = j
                nums[i], nums[mini_ind] = nums[mini_ind],nums[i]
                return nums
            nums = [64,78,34,43,87,99,46,65,897]
            print(selection_sort(nums))