intervals = [[1,3],[2,6],[8,10],[15,18]]

intervals.sort()

merged = []

for i in intervals:
    
    if merged == []:
        merged.append(i)

    elif i[0] <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], i[1])

    else:
        merged.append(i)

print(merged)
