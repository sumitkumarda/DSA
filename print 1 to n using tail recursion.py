def fun(i,n):
    if i >n:
        return
    fun(i+1,n)
    print(i)
    n = int(input("enter n: "))
    fun(1,n)