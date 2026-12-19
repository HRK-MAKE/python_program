# Given a string &#39;HelloWorld&#39;, shift all characters by 2 positions in the ASCII table (e.g., &#39;H&#39;becomes &#39;J&#39;).
a = "hello world"
b =""
for i in a:
    b+=chr(ord(i)+2)
print(b) 