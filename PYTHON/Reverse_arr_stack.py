import sys

class Stacks:
    def __init__(self, size):
        self.stack = []
        self.top = -1
        self.CAPACITY = size

    def isFull(self):
        return self.top == self.CAPACITY - 1

    def isEmpty(self):
        return self.top == -1

    def push(self, ele):
        if self.isFull():
            print("Stack Overflow")
        else:
            self.top += 1
            self.stack.append(ele)

    def pop(self):
        if self.isEmpty():
            return None
        else:
            ele = self.stack[self.top]
            self.stack.pop()
            self.top -= 1
            return ele

    def traverse(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print("Stack Elements:")
            for i in range(self.top, -1, -1):
                print(self.stack[i])

    def reverseArray(self, arr):
        # Push all array elements into stack
        for i in arr:
            self.push(i)

        # Pop elements back into array
        reversed_arr = []

        while not self.isEmpty():
            reversed_arr.append(self.pop())

        return reversed_arr


if __name__ == '__main__':
    
    arr = []

    print("Enter array elements:")
    for i in range(n):
        arr.append(int(input()))

    obj = Stacks(n)

    rev = obj.reverseArray(arr)

    print("Reversed Array:")
    print(rev)