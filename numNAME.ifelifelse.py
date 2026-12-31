#Program for accepting any Digit and display Its Name
val=int(input("ENTER ANY DIGIT:"))
if val==0:
    print("{} IS ZERO".format(val))
elif val==1:
    print("{} IS ONE".format(val))
elif val==2:
    print("{} IS TWO".format(val))
elif val==3:
    print("{} IS THREE".format(val))
elif val==4:
    print("{} IS FOUR".format(val))
elif val==5:
    print("{} IS FIVE".format(val))
elif val==6:
    print("{} IS SIX".format(val))
elif val==7:
    print("{} IS SEVEN".format(val))
elif val==8:
    print("{} IS EIGHT".format(val))
elif val==9:
    print("{} IS NINE".format(val))
elif val>9:
    print("{} IS NUMBER PLEASE ENTER DIGIT".format(val))
elif val<0 and val in range(-1,-9,-1):
    print("{} IS -VE DIGIT PLEASE ENTER +VE DIGIT".format(val))
elif val<=-10:
    print("{} IS -VE NUMBER PLEASE ENTER +VE DIGIT".format(val))
print("PROGRAM EXECUTION IS DONE")
