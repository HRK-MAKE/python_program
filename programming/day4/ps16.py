#Find the length of the longest substring in &#39;abcabcbb&#39; that has no repeating characters.
s = "abcabcbb"
l = 0
b =""

for i in range(len(s)):
    sub =""
    for ch in s[i:]:
        if ch in sub:
            break
        sub += ch
    l = max(l, len(sub))
print(l)