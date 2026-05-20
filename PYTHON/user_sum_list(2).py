n = int(input("Enter size: "))

arr = []
for i in range(n):
    ele = int(input("Enter element: "))
    arr.append(ele)
    
even=0
odd=0
e1count=0
odcount=0

for i in range(len(arr)):

    if arr[i] % 2 == 0:
        even += arr[i]
        e1count += 1
        print("Even", even,e1count)

    else:
        odd += arr[i]
        odcount += 1
        print("Odd", odd,odcount)

