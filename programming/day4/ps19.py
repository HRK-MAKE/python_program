#Write a Python program to count the occurrence of each character in the string &#39;statistics&#39;.
a = "statistics"
b = {}
for i in a:
    if i not in b:
        b[i] = 1
    if i in b :
        b[i]+=1
print(b)