#Program for Generating Mul Table for a Given +VE Number
n=int(input("Enter a Number for Generating Mul Table:"))
if n<=0:
    print("INVALID INPUT")
else:
    for i in range(1,11):
        print("{}x{}={}".format(n,i,n*i))