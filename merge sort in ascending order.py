def merge_array(left, right):
    result = []
    i = 0
    j = 0
    n = len(left)
    m = len(right)
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < n:
        result.append(left[i])
        i += 1
    while j < m:
        result.append(right[j])
        j += 1
    return result
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge_array(left,right)
arr = [56,34,78,54,89,34,67,89,23,45,67,89,76,36]
print("original array:",arr)
sorted_arr = merge_sort(arr)
print("ascending order:",sorted_arr)