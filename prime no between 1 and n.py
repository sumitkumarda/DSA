i = int(input("Enter starting number: "))
n = int(input("Enter ending number: "))

for num in range(i, n + 1):
    if num > 1:
        for j in range(2, num):
            if num % j == 0:
                break
        else:
            print(num, end=" ")