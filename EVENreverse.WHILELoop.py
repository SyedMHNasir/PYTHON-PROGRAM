#prog for generating even number in reverse order
n=int(input("ENTER ANY VALUE:"))
if n<=0:
    print("INVALID INPUT")
else:
    while n>=1:
        if n%2==0:
            print("{}".format(n))
        n=n-1