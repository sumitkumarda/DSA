def reverse(arr, start, end):
    if start >= end:
        return
    arr[start], arr[end] = arr[end], arr[start]
    reverse(arr, start + 1, end - 1)
arr = [10, 20, 30, 40, 50]
reverse(arr, 0, len(arr) - 1)
print("Reversed Array:", arr)