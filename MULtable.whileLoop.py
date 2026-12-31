#Program for Generating Mul Table for a Given +VE Number
n=int(input("ENTER ANY VALUE:"))
if n<=0:
    print("INVALID INPUT")
else:
    i=1
    while i<=10:
        print("{}x{}={}".format(n,i,n*i))
        i=i+1