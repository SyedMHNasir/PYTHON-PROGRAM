#Areas of Different Figures
print("*"*50)
print("Areas of Different Figures")
print("*"*50)
print("\t\tC.Circle\n\t\tR.Rectangle\n\t\tS:Square\n\t\tT.Triangle\n\t\tE.Exit")
print("*"*50)
val=input("ENTER ANY OPTION FROM ABOVE:")
print("*"*50)
match(val):
    case 'C'|'c':
        print("\t\tAREA OF CIRCLE")
        radius=float(input("ENTER THE RADIUS:"))
        print("\t\tAREA OF CIRCLE={}".format(3.14159*(radius**2)))
    case 'R'|'r':
        print("\t\tAREA OF RECTANGLE")
        l,w= float(input("ENTER LENGTRH:")),float(input("ENTER WIDHT:"))
        print("\t\tAREA OF RECTANGLE={}".format(l*w))
    case 'S'|'s':
        print("\t\tAREA OF SQUARE")
        s = float(input("ENTER SIDE:"))
        print("\t\tAREA OF SQUARE={}".format(s*s))
    case 'T'|'t':
        print("\t\tAREA OF TRIANGLE")
        b,h= float(input("ENTER BASE:")),float(input("ENTER HEIGHT:"))
        print("\t\tAREA OF TRIANGLE={}".format(1/2*b*h))
    case 'E'|'e':
        print("\t\t\t\tTHANKS FOR USING PROGRAM")
    case _:
        print("\t\tYOU SELECTED A WRONG OPTION!!...PLEASE TRY AGAIN")
