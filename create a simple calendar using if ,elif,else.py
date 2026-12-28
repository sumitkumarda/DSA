month = int(input("enter the month name(1 - 12): "))
year = int(input("enter year:"))
if month == 1:
    print("january - 31 days")
elif month == 2:
    if year % 400 == 0:
        print("february - 29 days(leap year)")
        if year % 100 == 0:
            print("february - 28 days(not leap year)")
            if year % 4 == 0:
                print("february - 29 days(leap year)")
elif month == 3:
    print("march - 31 days")
elif month == 4:
    print("april - 30 days")
elif month == 5:
    print("may - 31 days")
elif month == 6:
    print("june - 30 days")
elif month == 7:
    print("july - 31 days")
elif month == 8:
    print("august - 31 days")
elif month == 9:
    print("september - 30 days")
elif month == 10:
    print("october - 31 days")
elif month == 12:
    print("november - 30 days")
else:
    print("december - 31 days")