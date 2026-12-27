arr = [5,9,4,8,3,7,2,6]
n = len(arr)
for i in range(1,n):
    key = arr[i]
    j = i-1
    while j >= 0 and arr[j] > key:
         arr[j+1] = arr[j]
         j -= 1
         arr[j+1] = key
print("sorted_array:",arr)