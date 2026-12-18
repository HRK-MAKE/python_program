def single(setA):
    s = set()
    for i in setA:
        if setA.count(i) == 1:
            s.add(i)
    return s
print(single([1,2,3,4,5,6,7,8,9,1,2,3]))

