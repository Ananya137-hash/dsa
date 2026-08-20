class Node:

    def __init__(self,val):
        self.val=val
        self.next=None


class reverse_linkedList:


    def __init__(self,val):
        self.head=val


# its a brute force solution - using stack (but not that appropriate )
    def reverse(self,val):
        self.head=val

        temp=self.head
        stack=[]
        while temp is not None:
           stack.append(temp.val)
           temp=temp.next 
        temp=self.head
        while temp is not None:  # time complexity=O(2n)
                                # space complexity =O(n)
            e=stack.pop()
            temp.val=e
            temp=temp.next
        return self.head

# Optimal solution :
    def Optimal(self,val):
        self.head=val

        temp=self.head
        
        prev=None

        while temp is not None : #time complexity -O(n)
                                    # time comp=O(1)
            front=temp.next

            temp.next=prev
            prev=temp
            temp= front
 
        return prev.val

        
