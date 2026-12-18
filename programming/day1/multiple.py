a = list(map(int, input("Enter the elements:").split()))
multi=1
for i in range (len(a)):
    multi *=a[i]
print("the multiple of elements is ",multi)