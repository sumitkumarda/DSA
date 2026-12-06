def fun():
    if n == 0:
        return
    print(n)
    fun(n-1)
    n = int(input("enter n: "))