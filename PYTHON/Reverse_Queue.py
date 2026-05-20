import sys

class Queue:
    def __init__(self):
        self.queue = []
        self.rear = -1
        self.front = 0
        self.CAPACITY = 5

    def isFull(self):
        if self.rear == self.CAPACITY - 1:
            return True
        else:
            return False

    def insert(self, ele):
        if self.isFull():
            print("Queue is overfull")
        else:
            self.rear = self.rear + 1
            self.queue.append(ele)
            print("You can insert the element")

    def traverse(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            for i in range(self.rear + 1):
                print(self.queue[i])

    def isEmpty(self):
        if self.rear == -1:
            return True
        else:
            return False

    def delete(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            ele = self.queue[self.front]

            for i in range(1, self.rear + 1):
                self.queue[i - 1] = self.queue[i]

            self.rear -= 1
            print("Deleted element is:", ele)

    def reverseQueue(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            stack = []

            while self.rear != -1:
                ele = self.queue[self.front]

                for i in range(1, self.rear + 1):
                    self.queue[i - 1] = self.queue[i]

                self.rear -= 1
                stack.append(ele)

            self.queue = []

            while len(stack) > 0:
                self.rear += 1
                self.queue.append(stack.pop())

            print("Queue Reversed")

    def peek(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            print("Top element is:", self.queue[0])

if __name__ == '__main__':
    obj = Queue()

    while True:
        print("1. insert")
        print("2. delete")
        print("3. Peek")
        print("4. Traverse")
        print("5. Reverse Queue")
        print("0. Exit")

        ch = int(input("select any choice: "))

        if ch == 1:
            ele = int(input("Enter data: "))
            obj.insert(ele)

        elif ch == 2:
            obj.delete()

        elif ch == 3:
            obj.peek()

        elif ch == 4:
            obj.traverse()

        elif ch == 5:
            obj.reverseQueue()

        elif ch == 0:
            sys.exit(0)