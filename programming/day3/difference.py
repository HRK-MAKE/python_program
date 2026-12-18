a = list(map(int, input("Enter the elements: ").split()))
b = list(map(int, input("Enter the elements: ").split()))

print((set(a) - set(b)) , (set(b) - set(a)))
