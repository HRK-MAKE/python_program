#Extract all digits from the string `abc123xyz456` and return their sum.
a = "abc123xyz456"
s = "1234567890"
sum = 0
for i in a:
    if i in s:
        sum+=int(i)
print(sum)