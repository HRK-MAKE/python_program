def co_jewels(jewels,stones):
    jewels = set(jewels)
    count = 0
    for i in stones:
        if i in jewels:
            count +=1
    return count
print(co_jewels("aA","aAAbAbb"))
