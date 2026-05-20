import sys

class Stacks:
    def __init__(self, size):
        self.stack = []
        self.top = -1
        self.CAPACITY = size   # User defined size

    def isFull(self):
        if self.top == self.CAPACITY - 1:
            return True
        else:
            return False

    def push(self, ele):
        if self.isFull():
            print("Stack Overflow")
        else:
            self.top += 1
            self.stack.append(ele)
            print(ele, "Value is pushed")

    def traverse(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print("Stack Elements:")
            for i in range(self.top, -1, -1):
                print(self.stack[i])

    def isEmpty(self):
        if self.top == -1:
            return True
        else:
            return False

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            ele = self.stack[self.top]
            self.stack.pop()
            self.top -= 1
            print(ele, "Value is popped")

    def peek(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print("Top element is:", self.stack[self.top])


if __name__ == '__main__':

    size = int(input("Enter Stack Size: "))   # User defines size
    obj = Stacks(size)

    while True:
        print("\n1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Traverse")
        print("0. Exit")

        ch = int(input("Select any choice: "))

        if ch == 1:
            ele = int(input("Enter data: "))
            obj.push(ele)

        elif ch == 2:
            obj.pop()

        elif ch == 3:
            obj.peek()

        elif ch == 4:
            obj.traverse()

        elif ch == 0:
            sys.exit()

        else:
            print("Invalid Choice")