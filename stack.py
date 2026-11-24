class node:
    def __init__(self,value):
        self.data=value
        self.next=None
class stack:
    def __init__(self):
        self.top=None
    def isempty(self):
        return self.top is None
    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print("poed element",temp.data)
            self.top=self.top.next
            temp=None
    
    def reverseString(self,string):
        temp = stack()

        for x in string:
            temp.push(x)

        print("Reverse: ",end="")
        while not temp.isEmpty():
            print(temp.pop(),end="")

        print()
    def reverseStack(self):
            reverseStack = stack()
            t = self.top
            while t:
                reverseStack.push(t.data)
                t=t.next
    
            print("Stack elements in reverse order: ")
            reverseStack.display()
    def print(self):
        temp=self.top
        print("stack data")
        while temp:
            print(temp.data)
            temp=temp.next
sta=stack()
sta1=stack()
sta.push(node(10))
sta.push(node(100))
sta.push(node(45))
sta.push(node(87))
sta.push(node(50))
sta.print()
# sta.pop()
# sta.print()
# sta.reverse()
# sta1.print()