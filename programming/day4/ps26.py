a = ["12345","67890","45678","13579"]
b=[]
for i in range(0,len(a),2):
    rev = a[i+1][::-1]
    t = str(int(a[i])+int(rev))
    if len(t) > 5:
        b.append(t[:5])
    else:
        b.append(t)
print(b)
