#Given a linked list, swap every two adjacent nodes and return its head.
#  You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)


#Example 1: Input: head = [1,2,3,4] Output: [2,1,4,3]
class Nodes(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_Linked_list(arr: list)-> object:


# Step 1: Create all nodes and keep track of the head
    head=Nodes(arr[0])
    current=head

    for val in arr[1:]:
        new_node=Nodes(val)
        current.next=new_node
        current=new_node


    return head




class Solution_():

    def swapPairs_main(self,head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None or head.next is None:
            return head
        dummy_head=head.next
        #print(dummy_head.val)
        prev=Nodes(0)
        prev.next=head
        


        while prev.next is not None and prev.next.next is not None:

                first=prev.next
                second=first.next

                first.next=second.next
                second.next=first

                prev.next=second

                prev=first


        return dummy_head

    

    
    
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
    sol=Solution_()
   
    head1 = create_Linked_list([5,9,1,7,6,1,9,2,8])
    
    #print("Example 1 Odd-Even: ",sol.brute_force_approach(head1))
    result=sol.swapPairs_main(head1)
    print("Original input:")
    sol.traversal(head1)

    print("After swapping:")
    sol.traversal(result)
 


