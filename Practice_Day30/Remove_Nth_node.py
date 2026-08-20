# Remove Nth node from LAst from a Linked List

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



class Solve:

# Brute Force solution ---
    def Brute_force(self,head,n):

        temp= head
        length= 0

        while temp is not None:

            length+=1
            temp=temp.next

        if length == n:
            New_head=head.next 
            del head
            return New_head

        position_to_stop= length-n 
        temp= head
        count=1

        while count<position_to_stop:
            temp=temp.next
            count+=1

        temp.next=temp.next.next   # time complexity= O(2N) => its done by using double pass

        return head  # space complexity -O(1)

# Optimal Solution --- Single pass

    def Optimal(self,head,pos):

        slow=head
        fast=head.next

        for _ in range(pos):
             fast=fast.next
        if fast== None:
             return head.next

        while fast.next is not None:
             slow= slow.next
             fast=fast.next
        slow.next=slow.next.next

        return head  # time complexity -O(n) , space comp= O(1)

             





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
    sol=Solve()
    # Example 1: Cycle exists (tail points to index 1)
    # List: 3 -> 2 -> 0 -> -4 -> (back to 2)
    head1 = create_Linked_list([5,9,1,7,6,1,9,2,8])
    #print("Example 1 Odd-Even: ",sol.brute_force_approach(head1))
    print("Remove Nth pos : ",sol.Optimal(head1,pos=3), sol.traversal(head1))
 