# --remove duplicates----


class NOde():

    def __init__(self,val,next=None,prev=None):
        self.val=val
        self.next=next
        self.prev=prev


class Solution():
    def __init__(self):
            self.head=None
    
    
    def create_doubly_linkedList(self,lst):
    
            if not lst:
                return 
            if self.head==None and len(lst)>0:  
    
                self.head=NOde(lst[0])
            current=self.head
    
            for val in lst[1:]:
    
                new_node=NOde(val)
                current.next=new_node
                new_node.prev=current
                current=current.next
    
            return self.head


## without taking extra any space --

    def remove_duplicates(self,head):
         
        prev=None
        curr=head
        if head is None :
              return head
        
        while curr.next is not None:

            nxt=temp.next
          
            if curr.val!=nxt.val:

                temp=temp.next
            else:

                if nxt.next is not None:
                    temp.next=nxt.next
                    nxt.next.prev=temp

                temp=temp.next

        return head

    def optimal_solution(self,head):

        curr=head
        

        while curr :

            if curr.prev and curr.val==curr.prev.val: 
                    if curr.prev==head:
                    
                           curr.prev=None
                           head=curr
                           
                    else:
                        curr.prev.prev.next=curr
                        curr.prev=curr.prev.prev

                    curr=curr.next
  
            curr=curr.next

        return head

    def removeDuplicates(self, head):
        cur = head  # Current node pointer for traversal
        
        while cur:
            # Check if current node is duplicate of previous node
            if cur.prev and cur.prev.val == cur.val:
                # Handle case where previous node is the head
                if cur.prev == head:
                    cur.prev = None        # Remove backward link
                    head = cur            # Update head to current node
                else:
                    # Remove the previous duplicate node by updating links
                    cur.prev.prev.next = cur     # Connect prev's prev to current
                    cur.prev = cur.prev.prev     # Connect current to prev's prev
            
            cur = cur.next  # Move to next node
        
        return head




    

    def Travarsed(self,head):
                
                        print("travarsing from head :",end=" ")
                        temp=head # self.head if we dont accsecpt head, coz its inside same class 
                        while temp:
                
                            print(temp.val , end=" ")
                            temp=temp.next
                        print( )
    

x=Solution()
#example 1
h1=x.create_doubly_linkedList([1,1,1,5,5,6,7,9,9])

x.Travarsed(h1)

print(" after removing duplicates::")
print()
h2=x.removeDuplicates(h1)
x.Travarsed(h2)






    