#If any cycle exsist in linked list - so Find the Length of the loop 
class Create_Node:

    def __init__(self,val):
        self.val=val
        self.next=None

## created a linked lists

def create_linked_list_with_cycle(arr, pos):
    """
    Creates a linked list from an array.
    :param arr: List[int] - input array of node values
    :param pos: int - index (0-indexed) where the tail points back to. 
                      Pass -1 for no cycle.
    :return: ListNode - the head of the linked list
    """
    if not arr:
        return None

    # Step 1: Create all nodes and keep track of the head
    head = Create_Node(arr[0])
    current = head
    nodes = [head]  # Store node references to easily connect the cycle later

    for val in arr[1:]:
        new_node = Create_Node(val)
        current.next = new_node
        current = new_node
        nodes.append(current)

    # Step 2: Create a cycle if pos is a valid index
    if pos != -1 and 0 <= pos < len(nodes):
        current.next = nodes[pos]  # Point the last node to the node at pos

    return head

class Solve:
    def Find_loop(self,head)->int :

        slow=head
        fast=head
        
        while fast is not None and fast.next is not None:
        
            slow=slow.next
            fast=fast.next.next 
        
            if slow==fast:  # if loop is exist
                slow=slow.next
                count=1
                while slow !=fast: # run a loop , with count value 0 , until again meet fast 
                    slow=slow.next  
                    count+=1

                return count   # tine complexity = O(N) / Space  comp= O(1)

        return None # if not find any loop or cycle 

if __name__ == "__main__":
    sol=Solve()
    # Example 1: Cycle exists (tail points to index 1)
    # List: 3 -> 2 -> 0 -> -4 -> (back to 2)
    head1 = create_linked_list_with_cycle([5,9,1,7,6,1,9,2,8], pos=3)
    print("Example 1 Has Cycle: ",sol.Find_loop(head1))  # Output: True

    # Example 2: Cycle exists (tail points to index 0)
    # List: 1 -> 2 -> (back to 1)
    head2 = create_linked_list_with_cycle([1, 2], pos=0)
    print("Example 2 Has Cycle: ",sol.Find_loop(head2))  # Output: True

    # Example 3: No cycle (pos = -1)
    # List: 1 -> None
    head3 = create_linked_list_with_cycle([1], pos=-1)
    print("Example 3 Has Cycle: ",sol.Find_loop(head3))  # Output: False




    