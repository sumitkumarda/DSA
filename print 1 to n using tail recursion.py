def fun(n, i=1):
    if i > n:
        return
    print(i)
    fun(n, i + 1)
n = int(input("Enter n: "))
fun(n)



