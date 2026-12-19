# Write a Python function to check if a string &#39;Abcdef&#39; starts with a vowel and ends with aconsonant.
a ="Abcdef"
b = "aeiouAEIOU"
c = "bcdfgjklmnpqstvxzBCDFGJKLMNPQSTVXZ"
if ((a[0] in b) and (a[-1] in c)):
    print(True)
else:
    print(False)