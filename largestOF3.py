#prog for finding largest of 3 numbers
a=float(input("ENTER FIRST NUMBER:"))
b=float(input("ENTER SECOND NUMBER:"))
c=float(input("ENTER THIRD NUMBER:"))
result= a if (a>b and a>c) else b if (b>a and b>c) else c if (c>b and c>a) else "ALL ARE EQUAL"
print("*"*50)
print("LARGEST OF({},{},{}) IS {}".format(a,b,c,result))