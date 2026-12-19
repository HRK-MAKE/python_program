#From the string `hello123world456`, extract numbers, concatenate them, and find their sum (`123 + 456`).
a = "hello123world456"
b = "1234567890"
c =""
for i in a:
    if i in b:
        print(i,end="")