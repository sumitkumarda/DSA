arr = [3,5,1,6,4,8,9,2]
n = len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print("sorted array:",arr)