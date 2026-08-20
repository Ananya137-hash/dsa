class Node:

    def __init__(self,val):

        self.val=val
        self.next=None

#acctually this is not that much efficient

node1=Node(5)
node2=Node(38)
node3=Node(8)
node4=Node(98)

node1.next=node2
node2.next=node3
node3.next=node4

'''
print(node1.val)
print(node1.next)
print(node2) # if u r trying to print an object , so it returns the address of it

print(node2.next.next.val)
'''

# efficient singly Linkedlist

class SinglyLinked_list:

    def __init__(self):
        self.head=None
        #self.val=val
        #self.next=None

    def append(self,val): # time complexity of this is = O(N)
        new_node=Node(val)

        if self.head==None:
            self.head=new_node

        else:
            current=self.head
            while current.next is not None:
                current=current.next
            current.next=new_node 


    def traversal(self):

        if self.head is None:
            print("This linked list is empty")

        
        else :
            current=self.head
            while current is not None:
                print(current.val, end=" ")
                current=current.next
            print( )

# insert a node at any specific position

    def insert_at(self, val, position): #time complexity =>O(n) and space=>O(1)
        new_node=Node(val)
        
        if position ==0:
            new_node.next=self.head
            self.head=new_node
        else:
            prev_node=None
            count=0
            curr=self.head
            while count<position and curr is not None:
                prev_node=curr
                curr=curr.next
                count+=1

            prev_node.next=new_node
            new_node.next=curr

# Delete a node
    def delete_node(self,val,position):
        temp=self.head
        if temp.next is not None:

            if temp.val==val:
                self.head=temp.next
                return
            else :
                prev=None
                
                found = False
                while temp is not None: # time comp= O(n)

                    if temp.val==val:
                        found=True
                        break
                    prev=temp
                    temp= temp.next

                if found:
                    prev.next=temp.next
                    
                    return
                else:
                    print("Node not found!!")






        

Sll=SinglyLinked_list()
Sll.append(7)
Sll.append(89)
Sll.append(6)
Sll.append(9)
Sll.append(12)
Sll.append(32)

Sll.traversal()


##inserting at specific position





