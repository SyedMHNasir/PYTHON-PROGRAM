#Generate 1 to N where N is +VE
n=int(input("ENTER HOW MANY NUMBERS YOU WANT TO GENERATE:"))
if n<=0:
    print("{} IS INVALID NUMBER".format(n))
else:
    i=1
    while i<=n:
        print("{}.".format(i))
        i=i+1
    else:
        print("*"*50)
    print("PROGRAM FINISHED")
