def duplicate(setA):
    s = set()
    for i in setA:
        if i in s:
            return True
        else:
            s.add(i)
    return False
print(duplicate([1,2,3,2,5,6]))