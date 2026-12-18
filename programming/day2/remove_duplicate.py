a =[2,4,5,6,7,4,2,1]
for i in a:
    if a.count(i) > 1:
        a.remove(i)
print(a)