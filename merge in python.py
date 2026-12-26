def merge_array(left, right):
    result = []
    i = 0
    j = 0
    n = len(left)
    m = len(right)
    while i<n and j<m:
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
left = [1,2,3,4]
right = [1,3,4,5]
print(merge_array(left,right))

