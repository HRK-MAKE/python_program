x = list(map(int, input("Enter the numbers: ").split()))
sum = 0
for i in range(len(x)):
    sum += x[i]
print("The sum of the elements", sum)