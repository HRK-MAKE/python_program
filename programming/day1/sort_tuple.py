list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
n = len(list)
for i in range(n):
    # Inner loop compares adjacent tuples
    for j in range(0, n - i - 1):
        # Compare the last element (-1) of the current tuple and the next tuple
        if list[j][-1] > list[j + 1][-1]:
            # Swap them if they are in the wrong order
            list[j], list[j + 1] = list[j + 1], list[j]

print(list)