#Program for accepting a Line of Text / Word and Display Its Chars
text=input("ENTER ANY LINE/TEXT:")
print("By using for loop: Forward Direction Without Indices")
for char in text:
    print(char)
print("*"*50)
print("By using for loop: Backward Direction Without Indices")
for char in text[::-1]:
    print(char)
print("*"*50)
print("By using for loop: Forward Direction With +VE Indices")
for ind in range(0,len(text),1):
    print(text[ind])
print("*"*50)
print("By using for loop: Forward Direction With -VE Indices")
for ind in range(-(len(text)),0):
    print(text[ind])
print("*"*50)
print("By using for loop: Backward Direction With +VE Indices")
for ind in range(len(text)-1,-1,-1):
    print(text[ind])
print("*"*50)
print("By using for loop: Backward Direction With -VE Indices")
for ind in range(-1,-(len(text))-1,-1):
    print(text[ind])