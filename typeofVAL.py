#prog for show +ve -ve or zero
value=float(input("ENTER VALUE:"))
res="+ve" if value>0 else "-ve" if value<0 else "ZERO"
print("\t {} is {} ".format(value,res))

