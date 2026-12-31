#program for Generating all Even Numbers within N, where N is +VE
n=int(input("ENTER ANY NUMBER:"))
if n<=0:
    print("INVALID NUMBER")
else:
    i=2
    while i<=n:
        print("{}".format(i))
        i=i+2