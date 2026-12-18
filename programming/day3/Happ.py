def is_happy(n):
    seen = set()

    while n != 1 and n not in seen:
        seen.add(n)
        for i in str(n):
            n = int(i)**2

    return n == 1

print(is_happy(20))  