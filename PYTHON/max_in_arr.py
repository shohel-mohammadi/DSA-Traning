# def find_max_min(arr):

#     max_num = max(arr)
#     min_num = min(arr)

#     print("Max =", max_num)
#     print("Min =", min_num)

# arr=[6,2,9,1,55,24]
# find_max_min(arr)

arr=[28,3,57,8,1,9]
max=arr[0]
min=arr[0]
for i in range(1,len(arr)):
    if max<arr[i]:
        max=arr[i]
    if min>arr[i]:
        min=arr[i]
print(max)
print(min)
