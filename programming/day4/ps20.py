#Write a Python function to toggle the case of each character in &#39;AbCdeF&#39; (e.g., convert to&#39;aBcDEf&#39;).
a = "AbCdEf"
b = ""
for i  in a:
    if ord(i)>97:
        b+=i.upper()
    else:
        b+=i.lower()
print(b)
