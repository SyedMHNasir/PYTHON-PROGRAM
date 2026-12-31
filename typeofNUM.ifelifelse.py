#Program for accepting any Numerical Value and Decide whether It is +VE OR -VE OR ZERO
val=float(input("Enter a number: "))
if val>0:
    print("{} IS +VE".format(val))
elif val<0:
    print("{} IS -VE".format(val))
else:
    print("{} IS ZERO".format(val))