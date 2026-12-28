units = int(input("enter the electricity units:"))
if units <= 100:
    bill = 100 * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
elif units <= 300:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5
else:
    bill = (100 * 2) + (100 * 3) + (100 * 5) + (units - 300) * 7
    print("the electricity bill = RS",bill)

    