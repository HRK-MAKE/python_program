a = input("Enter a string: ").lower()
s = set("abcdefghijklmnopqrstuvwxyz")
if s.issubset(set(a)):
    print("The string is a pangram")
else:
    print("The string is not a pangram")
    
