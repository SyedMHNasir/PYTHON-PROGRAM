#Problem:  Generate  1 to N where N is +VE
n=int(input("ENTER ANY VALUE:"))
if n<=0:
    print("INVALID INPUT")
else:
    for i in range(1,n+1):
        print("{}".format(i))