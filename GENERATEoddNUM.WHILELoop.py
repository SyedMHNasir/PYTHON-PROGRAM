#program for Generating all odd Numbers till n
n=int(input("ENTER ANY NUMBER: "))
if n<=0:
    print("INVALID INPUT")
else:
    i=1
    while i<=n:
        print("{}".format(i))
        i=i+2