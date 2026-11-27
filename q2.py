class node:
    def __init__(self, value):
        self.data = value
        self.next = None


class queue:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, new_node):
        if self.rear:
            self.rear.next = new_node
            self.rear = new_node
        else:
            self.front = self.rear = new_node

    def dequeue(self):
        if self.front:
            temp = self.front
            self.front = self.front.next

            if self.front == None:
                self.rear = None
                print("Now queue is empty")

            temp = None

        else:
            print("Queue is empty")

    def print(self):
        temp = self.front
        print("Queue data:")

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")
    def reverse_queue(self):
        stack = []

        temp = self.front

        while temp:
            stack.append(temp.data)
            temp = temp.next

        self.front = self.rear = None

        while stack:
            self.enqueue(node(stack.pop()))
    def merge_queue(self, q2):
        temp = q2.front

        while temp:
            self.enqueue(node(temp.data))
            temp = temp.next
    def identical(self, q2):
        temp1 = self.front
        temp2 = q2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                return False

            temp1 = temp1.next
            temp2 = temp2.next

        if temp1 == None and temp2 == None:
            return True

        return False



que = queue()

que.enqueue(node(15))
que.enqueue(node(67))
que.enqueue(node(55))
que.enqueue(node(100))
que.enqueue(node(88))

print("Original Queue:")
que.print()


print("\nQ4. Reverse Queue:")
que.reverse_queue()
que.print()


q2 = queue()

q2.enqueue(node(200))
q2.enqueue(node(300))
q2.enqueue(node(400))

print("\nSecond Queue:")
q2.print()

print("Merged Queue:")
que.merge_queue(q2)
que.print()


q3 = queue()

q3.enqueue(node(15))
q3.enqueue(node(67))
q3.enqueue(node(55))
q3.enqueue(node(100))
q3.enqueue(node(88))

print("\nQ6. Check Identical Queues:")

if que.identical(q3):
    print("Queues are Identical")
else:
    print("Queues are Not Identical")