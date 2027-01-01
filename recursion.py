#print lovely 4 times using recursion(head recursion)
count = 0

def fun():
    global count

    if count == 4:
        return

    print("lovely")
    count += 1
    fun()

fun()