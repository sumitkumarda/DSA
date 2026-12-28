a = int(input("enter the first number: "))
b = int(input("enter the second number: "))
c = int(input("enter the third number: "))
if (a <= b and a >= c) or (a >= b and a <= c):
    print("second largest number:" ,a)
elif (b <= a and b >= c) or (b >= c and b <= c):
    print("second largest number:" ,b)
else:
    print("second largest number:" ,c)