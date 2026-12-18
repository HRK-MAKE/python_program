a = input("Enter a string: ").lower()
s = set("abcdefghijklmnopqrstuvwxyz")
if s.issubset(set(a)):
    print(True)
else:
    print(False)
    
