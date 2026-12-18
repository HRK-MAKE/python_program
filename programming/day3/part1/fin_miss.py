a = int(input("Enter the number of elements: "))
b = set()
for i in range(a):
    c = int(input("Enter the element: "))
    b.add(c)
d = set(range(1, a+1))
e = d - b
if e:
    print("Missing elements:", e)
else:
    print("No elements are missing")
