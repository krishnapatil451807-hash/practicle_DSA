class node:
    def __init__(self,value):
        self.data=value
        self.next=None
class sll:
    def __init__(self):
        self.head=None
    def append(self,newnode):
        if self.head==None:
            self.head=newnode
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=newnode
    def insert(self,newnode,pos):
        if pos==1:
            self.head=newnode

        else:
            p=1
            temp=self.head
            while(p !=pos-1):
                temp=temp.next
                p+=1
            newnode.next=temp.next
            temp.next=newnode
    def delete(self,value):
        temp=self.head
        pre=None
        if temp is None:
            print("lisrt is empty ")
            return
        else:
            while temp and temp.data !=value:
                pre=temp
                temp=temp.next
                if temp == None:
                    print("value is not present")
                    return
                pre.next=temp.next
                temp=None
    def findMidNode(self):
        #Checking if LL is empty!
        if self.head == None:
            print("Linked List is empty!")
            return

        #Loop to check total no of nodes in LL
        total = 0
        t = self.head
        while t != None:
            total+=1
            t=t.next

        #Logic to find middle node by checking if no is even or odd.
        mid = total //2
        if total % 2 != 0:
            mid+=1
        count =1
        t = self.head
        #Loop to traverse till mid element and print its value!
        while count != mid:
            t=t.next
            count+=1
        print(f"Middle Node Value: {t.data}")
    def printConsecutiveValues(self):
        #checking if LL is empty
        if self.head == None:
            print("Linked List is empty!")
            return

        t = self.head
        i=1
        #Logic to pring consecutive sums
        while t.next:
            sum = t.data + t.next.data
            print(f"Sum of {i} + {i+1} nodes: {sum}",)
            i+=1
            t=t.next

    def print(self):
        temp=self.head
        while(temp):
            print(temp.data)
            temp=temp.next