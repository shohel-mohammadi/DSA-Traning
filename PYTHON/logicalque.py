num = int(input("Enter 4 digit number: "))

first = num // 100
second = num % 100

print("First part =", first)
print("Second part =", second)

add = first + second
print("Addition =", add)

square = add * add
print("Square =", square)

if square==num:
    print("Num is a tech no.")
else:
    print("Num is a non-tech no.")