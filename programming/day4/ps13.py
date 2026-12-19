# Check if the string `Programming` contains only unique characters.
a = "Programming"
if len(a) == len(set(a)):
    print(True)
else:
    print(False)
