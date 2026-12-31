#prog to check student is pass pr fail
name=input("ENTER STUDENT NAME:")
rno=int(input("ENTER STUDENT ROLL NO:"))
print("*"*50)
em=float(input("ENTER ENGLISH MARKS:"))
tm=float(input("ENTER TELUGU MARKS:"))
hm=float(input("ENTER HINDI MARKS:"))
mm=float(input("ENTER MATHS MARKS:"))
sm=float(input("ENTER SCIENCE MARKS:"))
print("*"*50)
print("NAME=",name)
print("ROLL-NO=",rno)
print("\tENGLISH MARKS:{}/100\n\tTELUGU MARKS:{}/100\n\tHINDI MARKS:{}/100\n\tMATHS MARKS:{}/100\n\tSCIENCE MARKS:{}/100".format(em,tm,hm,mm,sm,))
print("*"*50)
total=(em+tm+hm+mm+sm)
print("TOTAL:{}/500".format(total))
con="ENGLIS:PASS" if em>35 else "ENGLIS:FAIL","TELUGU:PASS" if tm>35 else "TELUGU:FAIL","HINDI:PASS" if hm>35 else "HINDI:FAIL","MATHS:PASS" if mm>35 else "MATHS:FAIL","SCIENCE:PASS" if sm>35 else "SCIENCE:FAIL",
print("*"*50)
print(con)
print("*"*50)
gpa=(total/500)*100
print("GPA=%0.2f"%gpa)
grade="A" if gpa>90 else "B" if gpa>75 else "C" if gpa>60 else "D" if gpa>55 else "E" if gpa>34 else "F"
print("GRADE=",grade)
print("*"*50)
print("*"*50)
status="PASS/PROMOTED" if em>34 and tm>34 and hm>34 and mm>34 and sm>34 else "FAIL/DETAINED"
print("STATUS=",status)
if status=="PASS/PROMOTED":
    print("CONGRATULATION!!")
if status=="FAIL/DETAINED":
    print("BETTER LUCK NEXT TIME")
print("*"*50)
print("NOTE:-STUDENT WILL BE PROMOTED IF ALL SUBJECT PASSED ELSE STUDENT WILL BE DETAINED IF ANY OF TEH SUBJECT WILL FAIL ")
print("*"*50)





