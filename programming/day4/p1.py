a = "Hello World"
print(len(a))
print(a.lower())
print(a.upper())
print(a[::-1])
c=0
v = "aeiouAeiou"
for i in a:
    if i in v:
        c+=1
print(c)
if a == a[::-1]:
    print("it is polindrome")
else:
    print("not")
print(len(a))
b = a.replace("World","python")
print(b)