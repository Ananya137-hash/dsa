#Find the middle of the Linked list:

#in leet code , they jusst provide the head 
# return the node
#if list is even length = SO, return the second middle 

class Node:

    def __init__(self,val):
        self.val=val
        self.next=None


class Middle_element:


    def __init__(self,val):
        self.head=val

# brute force solution 

    def middle_node(self,result: int)-> int:

        count=0
        temp=self.head
        while temp is not None:
            count+=1
            temp=temp.next

        middle=count//2
        temp=self.head
        for _ in range (0,middle): # time comp= O(n+n/2)
            temp=temp.next


        return temp

# Optimal solution       
    def Tortorise_harse(self):

        slow=self.head
        fast=self.head
        while fast is not None and fast.next is not None: # time comp=> O(n/2) 

            slow=slow.next          #space comp=O(1)
            fast=fast.next.next

        return slow 
    

