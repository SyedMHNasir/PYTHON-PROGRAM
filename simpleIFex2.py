#Program for Cal Simple Interest By using Simple if statement
p=float(input("ENTER PRINCIPLE AMOUNT: "))
t=float(input("ENTER TIME: "))
r=float(input("ENTER RATE OF INTEREST: "))
print("*"*50)
if p>0 and t>0 and r>0:
    print("PRINCIPLE AMOUNT={}".format(p))
    print("TIME={}".format(t))
    print("RATE OF INTEREST={}".format(r))
    si=(p*t*r)/100
    print("SIMPLE INTEREST(SI)={}".format(si))
print("*"*50)
if p<=0:
    print("{} is negative number".format(p))
if t<=0:
    print("{} is negative number".format(t))
if r<=0:
    print("{} is negative number".format(r))
