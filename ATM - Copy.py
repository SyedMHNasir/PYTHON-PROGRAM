#Program for Withdraw the Money from ATM Machine
#ArithmeticOpEx9.py
wamt=int(input("Enter How Much you want to withdraw:"))
n500=wamt//500
wamt=wamt%500
n200=wamt//200
wamt=wamt%200
n100=wamt//100
wamt=wamt%100
print("-------------------------------")
print("Number of 500={}".format(n500))
print("Number of 200={}".format(n200))
print("Number of 100={}".format(n100))
print("-------------------------------")