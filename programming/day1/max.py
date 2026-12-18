a = list(map(int, input("Enter the elements:").split()))
max = 0
for i in range(len(a)):
    if a[i]>max:
        max=a[i]
print("the maximum element is ",max)