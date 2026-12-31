#Program for accepting any Digit and display Its Name
d=int(input("ENTER ANY DIGIT:"))
if d==0:
    print("{} IS ZERO".format(d))
else:
    if d==1:
        print("{} IS ONE".format(d))
    else:
        if d==2:
            print("{} IS TWO".format(d))
        else:
            if d==3:
                print("{} IS THREE".format(d))
            else:
                if d==4:
                    print("{} IS FOUR".format(d))
                else:
                    if d==5:
                       print("{} IS FIVE".format(d))
                    else:
                        if d==6:
                            print("{} IS SIX".format(d))
                        else:
                            if d==7:
                                print("{} IS SEVEN".format(d))
                            else:
                                if d==8:
                                   print("{} IS EIGHT".format(d))
                                else:
                                    if d==9:
                                        print("{} IS NINE".format(d))
                                    else:
                                        if d>9:
                                            print("{} IS NUMBER PLEASE ENTER DIGIT".format(d))
                                        else:
                                            if d<0 and d in range(-1,-9,-1):
                                                print("{} -ve DEGIT PLEASE ENTER +VE DIGIT".format(d))
                                            else:
                                                print("{} IS -ve NUMBER PLEASE ENTER +VE DEGIT".format(d))

print("PROGRAM END")





