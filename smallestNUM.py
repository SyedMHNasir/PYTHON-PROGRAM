#prog for finding smallest number
f=float(input("ENTER FIRST NUMBER:"))
s=float(input("ENTER SECOND NUMBER:"))
m=f if f<s else s if f>s else "BOTH NUMBERS ARE EQUAL"
print("min({},{})={}".format(f,s,m))