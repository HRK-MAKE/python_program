a = input("enter a string")
b ="aeiouAEIOU"
re = ""
for i in a :
    if i not in b:
        re += i
print(re)