arr = [1,2,3,4,5,6]
k = 2
n = len(arr)
rotations = k % n
for i in range(0, rotations):
   e = arr.pop()
   arr.insert(0,e)
print(arr)