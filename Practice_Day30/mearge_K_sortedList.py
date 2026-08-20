class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(arr):
    if not arr:
        return None

    head = Node(arr[0])
    current = head

    for val in arr[1:]:
        current.next = Node(val)
        current = current.next

    return head

class Solution:

    def merge(self,head1,head2):

        First=head1
        sec=head2
        temp=Node(0)
        dummy=temp
        
        

        while First is not None and sec is not None:

            if First.val <= sec.val:

                temp.next=First
                First=First.next

            else:

                temp.next=sec
                sec=sec.next
                
            temp=temp.next

        if First is not None:
            temp.next=First

            #First=First.next
        if sec is not None:

            temp.next=sec
            #sec=sec.next


        return dummy.next
        
                            

         

    def Merge_K_sorted_linkedLists(self,list):
        if not list:
            return None
        
        

        while len(list)>1:
            result=[]
            for i in range(0,len(list),2):

                if i+1<len(list):
                    merged=self.merge(list[i],list[i+1])
                    
                else:
                    merged=list[i]

                
                result.append(merged)

            list=result

        return list[0]

    def traversal(self, head):

        current = head

        while current is not None:
            print(current.val, end=" ")
            current = current.next

        print()


lists = [[1,4,5], [1,3,4], [2,6]]

linked_lists = []

for arr in lists:
    head = create_linked_list(arr) # created one by one linked lists
    linked_lists.append(head)   #adding the heads on nested linked list

# traverse the linkedlists One by one  using stored heads in a list
for head in linked_lists:

    current = head
    while current:
        print(current.val, end=" ")
        current = current.next
    print()

s1=Solution()
result=s1.Merge_K_sorted_linkedLists(linked_lists) #  passing the list 

print("Merged linked list:")
s1.traversal(result)


