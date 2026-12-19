#From the string &#39;level12345&#39;, separate letters and numbers into two different strings and print them.
a = "level12345"
b = "1234567890"
c =""
d = ""
for i in a :
    if i  in b:
        c +=i
    else:
        d +=i
print(d)
print(c)