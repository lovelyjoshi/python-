print lovely 4 times using recursion(tail recursion)
count = 0

def fun():
    global count

    if count == 4:
        return

    count += 1
    fun()
    print("lovely")

fun()