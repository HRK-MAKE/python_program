a = list(map(int, input("Enter the elements:").split()))
min = 99999
for i in range(len(a)):
    if a[i]<min:
        min=a[i]
print("the minimum element is ",min)