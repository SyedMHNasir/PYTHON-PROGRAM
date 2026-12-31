#prog for finding absolute value of a single number
val=int(input("ENTER ANY  NUMBER:"))
av= -val if (val<0) else val
print("*"*50)
print("ABSOLUTE VALUE OF {} IS |{}|".format(val,av))
print("*"*50)