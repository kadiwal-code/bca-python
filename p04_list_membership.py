first = [10, 20, 30, 30, 40]
second = [30, 40, 50, 60]
common = []
different = []

for item in first + second:
    if item in first and item in second:
        if item not in common:
            common.append(item)
    elif item not in different:
        different.append(item)

print("Common:", common)
print("Non-common:", different)
