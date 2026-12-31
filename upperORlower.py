#program to check whether a character is uppercase or lowercase
data=str(input("ENTER YOUR DATA :"))
con=data.isupper() if data.isupper() else data.isupper()
rslr= "UPPERCASE" if con==True else "LOWERCASE"
print(rslr)