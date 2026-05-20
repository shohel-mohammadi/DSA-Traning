arr1 = [1, 2, 2, 1]
arr2 = [2, 2]

intersection = []

for i in arr1:
    if i in arr2 and i not in intersection:
        intersection.append(i)

print(*intersection)