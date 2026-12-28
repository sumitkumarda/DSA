a = float(input("enter the first number:"))
op = input("enter the operator(+,-,*,/):")
b = float(input("enter the second number:"))
if op == "+":
    print("result = ",a+b)
elif op == "-":
    print("result = ",a-b)
elif op == "*":
    print("result = ",a*b)
elif op == "/":
    if b !=0:
        print("result = ",a/b)
    else:
        print("cannot divide by 0")
else:
    print("invalid operator")
