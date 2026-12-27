arr = [5,1,6,2,3,8,4,9]
n = len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j] < arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print("sorted array:",arr)