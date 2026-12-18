a = list(map(int, input("Enter the elements: ").split()))
b = set(a)
d = set(range(1, len(a)+1))
e = d - b
if e:
    print(sorted(e))
else:
    print("No elements are missing")
