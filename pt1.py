input = open("input.txt","r")
common = {}
for i in input.readlines():
    if i.strip() in common:
        common[i.strip()] += 1
    else:
        common[i.strip()] = 1

sortednums = sorted(common, key=common.get, reverse=True)
print(int(sortednums[0]) * int(sortednums[1]) * int(sortednums[2]))
