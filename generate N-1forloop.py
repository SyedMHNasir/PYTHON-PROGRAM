#Problem: Generate N to 1 where N is +VE
n=int(input("ENTER ANY NUMBER:"))
if n<=0:
    print("INVALID INPUT")
else:
    for i in range(n,0,-1):
        print("{}".format(i))