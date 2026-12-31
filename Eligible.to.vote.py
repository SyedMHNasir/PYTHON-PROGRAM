#Prog for whether a person is eligible to vote based on age
print("*"*50)
name=input("ENTER YOUR NAME:")
age=int(input("ENTER YOUR AGE:"))
elig="ELIGIBLE FOR VOTE" if age>18 else "NOT ELIGIBLE FOR VOTE.YOU MUST BE ABOVE 18+"
print("*"*50)
print("\tNAME:{}\n\tAGE:{}\n\tNOTE:{}".format(name,age,elig))
print("*"*50)