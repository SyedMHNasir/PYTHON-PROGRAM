#Program for accepting any Numerical Value and Decide whether It is =VE OR -VE OR ZERO
val=float(input("ENTER ANY NUMBER"))
if val>0:
    print("{} is +ve".format(val))
else:
    if val<0:
        print("{} is -ve".format(val))
    else:
        print("{} is ZERO".format(val))
print("program end")