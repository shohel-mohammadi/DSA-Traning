def linear_search(n, arr, target):
    value = False

    for i in range(n):
        if target != arr[i]:
            value = False
        else:
            value = True
            loc = i
            print("Search is successful, found at loc", loc)
            break
    if value == False:
        print("Element not found")

if __name__ == '__main__':
    n = int(input("Enter size: "))
    arr = []
    for i in range(n):
        arr.append(int(input()))
    target = int(input("Enter no. which is to be search: "))
    linear_search(n, arr, target)