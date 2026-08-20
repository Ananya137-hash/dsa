# reverse a doubly linked -list 


class NOde():

    def __init__(self,val,next=None,prev=None):
        self.val=val
        self.next=next
        self.prev=prev

class Doubly_LinkedList():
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

# __brute force solution --- reverse a doubly linked list 
    def brute_force_solution(self):

         # using a extra space- stack 
        mystack=[]

        temp=self.head
        while temp is not None:

            mystack.append(temp.val)
            temp=temp.next

        temp=self.head
        while temp is not None:
            e=mystack.pop()     
            temp.val=e
            temp=temp.next  # time complexity= O(2n) & Space complexity = O(n)

        return self.head

## -- Optimal Solution --- 

    def optimal_solution(self):

         # with out using any extra space
        if self.head.next is None or self.head is None:
            return self.head
        
        curr=self.head 
        prv=None
        
        while curr is not None:
            front=curr.next
            curr.next=prv
            curr.prev=front
            
            
            prv=curr
            curr=front

        return prv

    def Travarsed(self,head):
    
            print("travarsing from head :",end=" ")
            temp=head # self.head if we dont accsecpt head, coz its inside same class 
            while temp:
    
                print(temp.val , end=" ")
                temp=temp.next
            print( )

lists=[4.5,8,"ana",89,3.900,3,6,9]

sol=Doubly_LinkedList()

linked_list=sol.create_doubly_linkedList(lists)

sol.Travarsed(linked_list)

h1=sol.optimal_solution()

print("/n after reverse the Doubly Linked List:-")
sol.Travarsed(h1)








    






    