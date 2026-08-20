# Find Odd -even linked list 

class Nodes:

    def __init__(self,val):

        self.val=val
        self.next=None



def create_Linked_list(arr: list)-> object:


# Step 1: Create all nodes and keep track of the head
    head=Nodes(arr[0])
    current=head

    for val in arr[1:]:
        new_node=Nodes(val)
        current.next=new_node
        current=new_node


    return head

class Odd_even:

    def __init__(self):
        pass

## Brute force solution using extra space

    def brute_force_approach(self,head):

        
        if head == None or head.next==None:
            return None
        odd_even=[]
        temp=head
        while temp and temp.next:
            odd_even.append(temp.val)
            temp=temp.next.next
        temp=head.next
        while temp and temp.next:   
            odd_even.append(temp.val)
            temp=temp.next.next

        temp=head
        index=0
        while temp is not None:
            temp.val=odd_even[index]
            index+=1
            temp=temp.next

        return head    # time complexity =O(2n)/O(n)
    #space complexity=O(n)
    
##  Optimal Solution , without taking any extra space

    def Optimal(self,head):

        odd= head
        even=head.next
        
        even_head=head.next
        
        if head== None and head.next==None:
            return None

     #   while odd and odd.next.next:
        #    odd.next= odd.next.next
       #     odd=odd.next

        while even and even.next :
            odd.next= odd.next.next
            odd=odd.next
            even.next= even.next.next
            even=even.next

        odd.next=even_head

        return head
        #return head, head.val ,head.next,head.next.val # time complexity=O(n/2) and space O(1)

    def traversal(self,head):
    
            if head is None:
                print("This linked list is empty")
    
            
            else :
                current=head
                while current is not None:
                    print(current.val, end=" ")
                    current=current.next
                print( )


    
if __name__ == "__main__":
    sol=Odd_even()
    # Example 1: Cycle exists (tail points to index 1)
    # List: 3 -> 2 -> 0 -> -4 -> (back to 2)
    head1 = create_Linked_list([5,9,1,7,6,1,9,2,8])
    #print("Example 1 Odd-Even: ",sol.brute_force_approach(head1))
    print("Example 1 Odd-Even: ",sol.Optimal(head1), sol.traversal(head1))


