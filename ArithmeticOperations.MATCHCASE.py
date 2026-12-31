#program for Implementing all Arithmetic Operations By using   Match Case
print("="*50)
print("\tARITHMETIC OPERATIONS")
print("="*50)
print("\t\t1.Addition")
print("\t\t2.Subtraction")
print("\t\t3.Multiplication")
print("\t\t4.Division")
print("\t\t5.Floor Division")
print("\t\t6.Modulo Division")
print("\t\t7.Exponentiation")
print("\t\t8.Exit")
print("="*50)
val=float(input("ENTER ANY OPTION:"))
match(val):
    case 1:
        print("/t/t1.Addition")
        a,b=float(input("ENTER FIRST VALUE:")),float(input("ENTER SECOND VALUE:"))
        print("\t\tsum({},{})={}".format(a,b,a+b))
    case 2:
        print("\t\t2.Subtraction")
        a,b =float(input("ENTER FIRST VALUE:")), float(input("ENTER SECOND VALUE:"))
        print("\t\tsub({},{})={}".format(a,b,a-b))
    case 3:
        print("\t\t3.Multiplication")
        a,b =float(input("ENTER FIRST VALUE:")), float(input("ENTER SECOND VALUE:"))
        print("\t\tmul({},{})={}".format(a,b,a*b))
    case 4:
        print("\t\t4.Division")
        a,b =float(input("ENTER FIRST VALUE:")), float(input("ENTER SECOND VALUE:"))
        print("\t\tdiv({},{})={}".format(a,b,a/b))
    case 5:
        print("\t\t5.Floor Division")
        a,b =float(input("ENTER FIRST VALUE:")), float(input("ENTER SECOND VALUE:"))
        print("\t\tFloorDiv({},{})={}".format(a,b,a//b))
    case 6:
        print("\t\t6.Modulo Division")
        a,b =float(input("ENTER FIRST VALUE:")), float(input("ENTER SECOND VALUE:"))
        print("\t\t({},{})={}".format(a,b,a%b))
    case 7:
        print("\t\t7.Exponentiation")
        a,b =float(input("ENTER BASE VALUE:")), float(input("ENTER POWER VALUE:"))
        print("\t\tExp({},{})={}".format(a, b, a**b))
    case 8:
        print("\t\tTHANKS FOR USING PROGRAM")
    case _:
        print("\t\tYOU SELECTED A WRONG OPTION!!...PLEASE TRY AGAIN")
