#program for accepting any value and Decide whether It is Palindrome or not
value=input("ENTER ANY VALUE:")
res = "palindrome" if value==value[ : :-1] else "not palindrome"
print("\t{}  is {}".format(value,res))
