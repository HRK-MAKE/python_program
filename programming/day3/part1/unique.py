a = "helo"
b = False
for i in a:
    if a.count(i) <= 1:
        b = True
    else:
        b = False
        break
if b:
    print("all characters are unique")
else:
    print("all characters are not unique")