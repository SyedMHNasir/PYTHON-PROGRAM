#Generate  N to 1 where N is +VE
n=int(input("ENTER FROM WHERE TO START: "))
if n<=0:
    print("{} IS INVALID".format(n))
else:
    i=n
    while n>=1:
        print("{}".format(n))
        n=n-1
print("PROGRAM FINISHED10")