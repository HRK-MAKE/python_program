#Find all substrings of the string &#39;abc&#39; and print them.
a = "abc"
s = []
for i in range(len(a)):
    c = ""
    for j in range(i,len(a)):
        c+=a[j]
        s.append(c)
print(s)   