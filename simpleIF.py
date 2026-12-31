#Program for accepting any Numerical Value and Decide whether It is +VE OR -VE OR ZERO
num=float(input("ENTER ANY NUMBER:"))
if num>0:
    print("{} is +ve".format(num))
if num<0:
    print("{} is -ve".format(num))
if num==0:
    print("{} is zero".format(num))