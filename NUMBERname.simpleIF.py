#Program for accepting any Digit and display Its Name
num=int(input("ENTER ANY DIGIT:"))
print("*"*50)
if num==0:
    print("{} is zero".format(num))
if num==1:
    print("{} is one".format(num))
if num==2:
    print("{} is two".format(num))
if num==3:
    print("{} is three".format(num))
if num==4:
    print("{} is four".format(num))
if num==5:
    print("{} is five".format(num))
if num==6:
    print("{} is six".format(num))
if num==7:
    print("{} is seven".format(num))
if num==8:
    print("{} is eight".format(num))
if num==9:
    print("{} is nine".format(num))
if num>9:
    print("{} is number please enter digit".format(num))
if num<0 and num>=-9:
    print("{} is -ve digit".format(num))
if num<=-10:
    print("{} is negative number please enter a positive digit".format(num))
