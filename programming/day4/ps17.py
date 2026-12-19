#check if the string abcd1234 is alphanumeric.
a = "abcd1234"
b = "abcdefghijklmnopqrstuvwxyz"
c = "1234567890"
s = False
for i in a:
    if ((i in b) or (i in c)):
        s = True
    else:
        s = False
print(s)