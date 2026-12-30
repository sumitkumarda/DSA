def partition(nums, low, high):

    pivot = nums[low]

    i = low
    j = high

    while i < j:

        while nums[i] <= pivot and i <= high - 1:
            i += 1

        while nums[j] > pivot and j >= low + 1:
            j -= 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]

    return j


def quick_sort(nums, low, high):

    if low < high:

        partition_ind = partition(nums, low, high)

        quick_sort(nums, low, partition_ind - 1)

        quick_sort(nums, partition_ind + 1, high)


nums = [34, 45, 87, 32, 98, 63, 97, 42, 76]

print("Before sorting:", nums)

quick_sort(nums, 0, len(nums) - 1)

print("After sorting:", nums)