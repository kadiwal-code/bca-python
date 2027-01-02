first = [10, 20, 30, 40]
second = [30, 40, 50, 60]
common = []
different = []
for item in first:
    if item in second:
        common.append(item)
    else:
        different.append(item)
for item in second:
    if item not in first:
        different.append(item)
print("Common:", common)
print("Non-common:", different)
