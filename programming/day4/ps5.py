a ="Technology"
b = "aeiouAEIOU"
c = "bcdfgjklmnpqstvxzBCDFGJKLMNPQSTVXZ"
x = 0
y = 0
for i in a:
    if i in b:
        x+=1
    elif i in c:
        y+=1
print(x,y)