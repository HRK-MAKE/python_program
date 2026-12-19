#Write a program to remove all duplicate characters from the string `Mississippi`.
a = "Mississippi"
s = ""
for i in a :
    if i not in s:
        s +=i
print(s)