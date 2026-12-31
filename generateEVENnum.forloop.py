#program for Generating all Even Numbers within N, where N is +VE
n=int(input("ENTER ANY NUMBER:"))
if n<=0:
    print("INVALID INPUT")
else:
    for i in range(2,n+1,2):
        print("{}".format(i))