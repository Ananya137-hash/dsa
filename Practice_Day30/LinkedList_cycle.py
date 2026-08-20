# Linked List cycle  
#return only true -if cycle exists or false ,if not

class Node:

    def __init__(self,val):
        self.val=val
        self.next=None


class linkedList_cycle:


    def __init__(self,val):
        self.head=val


# Its a brute force solution 
    def is_cycle(self):
        my_Set=set()
        temp=self.head

        while temp is not None:  # running a loop until temp is not none 

            if temp in my_Set: #checking if temp is in the set()
                return True   # if YES ,so it return True - means cycle is there
            my_Set.add(temp) # or else , add temp in myset

            temp=temp.next # and increase temp value

        return False
    # it takes - time complexity= O(N)
    # space compl= O(n)

#  optimal solution of it , without takinf any extra space 

# using tortorise and horse approach

    def Optimal(self):

        slow=self.head
        fast=self.head

        while fast is not None and fast.next is not None:

            slow=slow.next       # time complexity= O(n)
                                 # space complexity =O(1)
            fast=fast.next.next

            if slow==fast:
                return True
        return False
              
        

