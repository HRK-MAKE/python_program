setA = {10,20,30}
setB = {30,40,50,60}
setA.add(40)
setA.update([80,90])
print(setA)
setA.remove(20)
c = setA.copy()
print(c)
c.pop()
print(c)
print(setA&setB)
print(setA-setB)
print(setA|setB)
print(setA^setB)
