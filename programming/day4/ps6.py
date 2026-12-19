#Find the first non-repeating character in the string 'developer'.
a = "developer"
for i in a:
    c = 0
    for j in a:
        if i == j:
            c +=1
    if c == 1:
        print(i)
        break