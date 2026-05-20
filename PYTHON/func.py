#1. define function
def add():
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    res=a+b
    print("Addition is ",res)

if __name__=='__main__':
    add()


#2. Function with parameter
if __name__=='__main__':
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    add(a,b)


#3. Function with parameter and with return value
def add(a,b):
    res=a+b
    return res

if __name__=='__main__':
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    r=add(a,b)
    print("Addition is ",r)


#4. Function with parameter and with return value multiple times
def add(a,b):
    res1=a+b
    res2=a-b
    res3=a*b
    return res1,res2,res3

if __name__=='__main__':
    a=int(input("Enter a: "))
    b=int(input("Enter b: "))
    res1,res2,res3=add(10,20)

    print("mul= ",res3)
