def fun(n):
    if n == 0:
        return

    fun(n - 1)
    print("Sumit")

fun(5)