a = "hello"
vov = "aeiou"
b = False
for i in a:
    if i in vov:
        b = True
        break
if b:
    print("vowels are present")
else:
    print("vowels are not present")   