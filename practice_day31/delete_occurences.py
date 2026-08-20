# delete all occurences of a key ,
#k=2 , so delete the nodes whos value is 2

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

    def delete_key(self,key):

        if self.head.next is None:        
            if self.head.val==key:
              return None
            else:

                print("Not found!!")
                return 

        temp=self.head
        pree=None
        new_head=self.head
        while temp is not None:
            

            if temp.val==key:
                if pree is not None:
                    pree.next=temp.next

                if temp.next is not None:

                        temp.next.prev=temp.prev
                if temp==new_head:
                     new_head=new_head.next
                     
            pree=temp
            temp=temp.next
            

        return new_head    # time compl=O(n) && space comp=O(1)

    def Travarsed(self,head):
        
                print("travarsing from head :",end=" ")
                temp=head # self.head if we dont accsecpt head, coz its inside same class 
                while temp:
        
                    print(temp.val , end=" ")
                    temp=temp.next
                print( )


x=Doubly_LinkedList()
#example 1
#h1=x.create_doubly_linkedList([1,2,3,4,5,2,7,2,9])

#example 2
h1=x.create_doubly_linkedList([2,2,4,5,2,7,2,9])

#example 3
#h1=x.create_doubly_linkedList([2])
x.Travarsed(h1)
print('\n')

h2=x.delete_key(2)

x.Travarsed(h2)

