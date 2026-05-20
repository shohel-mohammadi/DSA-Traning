num = int(input("Enter 6 digit number: "))
save=num

first = num % 100
num=num//100
second = num % 100
num=num//100
third = num % 100
num=num//100

print("First part =", first)
print("Second part =", second)
print("Third part =", third)

add = first + second + third
print("Addition =", add)

square = add * add * add
print("Square =", square)

if square==num:
    print("Num is a tech no.")
else:
    print("Num is a non-tech no.")