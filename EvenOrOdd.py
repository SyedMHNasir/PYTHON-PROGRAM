#program for accepting any Numerical +Value and Decide
#Whether It is Even Or ODD. If the Value is -ve then Display Invalid Input
value=float(input("ENTER THE VALUE:"))
res="EVEN" if value%2==0 else "ODD" if value>0 else "invalid input"
print("{} is {}".format(value,res))