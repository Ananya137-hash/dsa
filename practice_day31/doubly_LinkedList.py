# how to create , delete, trevarse an Linked list

class NOde():

    def __init__(self,val,next=None,prev=None):
        self.val=val
        self.next=next
        self.prev=prev

        

class Doubly_LinkedList():

# --- how creates a doubly linked list ---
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

# ---Insert at head ---

    def insert_head(self,val):
        new_node=NOde(val)

        if not self.head:

            self.head=new_node    # time complexity= O(1)
        else:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node


        return self.head

## -- append at last node ---

    def Append_last(self,val):

        new_node=NOde(val)

        if self.head is None:
            self.head=new_node

        else:
            current=self.head
            while current.next:   # running this loop ,till current.next=none
                current=current.next

            # after the loop finised , current pointed at last node

            current.next=new_node # adding new node
            new_node.prev=current
# time complexity -O(n)

    ## traverse a doubly linked list

    def Travarsed(self):

        print("travarsing from head :",end=" ")
        temp=self.head # self.head if we dont accsecpt head, coz its inside same class 
        while temp:

            print(temp.val , end=" ")
            temp=temp.next
        print( )
    # --now travarsing from end 
    def Travarse_tail(self):

        print("travaesing from tail:", end=" ")
        temp = self.head

        if not temp:
            print()
            return
        while temp.next:
            temp = temp.next

        while temp:    # if here only set temp: last tamp=temp.next=None
            print(temp.val,end=" ")
            temp=temp.prev
        print()

    def delete_head(self):

        
        self.head=self.head.next
        self.head.prev=None


    def delete_tail(self):
            temp=self.head
            while temp.next.next:
                temp=temp.next
            temp.next=None

    def insert_val(self,val,posi):

        new_node=NOde(val)
        if posi==0:
            new_node.next=self.head
            self.head.prev=new_node
            #or 
            self.insert_head(val)
            return 

        temp=self.head
        count=0
        while temp and count< posi-1:
            temp=temp.next
            count+=1
        if temp is  None:
            print("Position out of bound:")
            return
        
        new_node.next=temp.next
        new_node.prev=temp
        if temp.next:
            temp.next.prev=new_node
        temp.next=new_node

# delete any target value --

    def delete_val(self,target):
        if self.head.val==target:
            self.head=self.head.next
            self.head.prev=None
            return
        temp=self.head.next
        while temp.next:
            if temp.val==target:
                temp.prev.next=temp.next
                temp.next.prev=temp.prev
                return
            temp=temp.next

        if temp.val==target:
            temp.prev.next=None

## -- delete -in- between (at any position)




lists=[4.5,8,"ana",89,3.900,3,6,9]

sol=Doubly_LinkedList()

linked_list=sol.create_doubly_linkedList(lists)
sol.Travarsed()

print("\n--- Next Tests ---")

x=Doubly_LinkedList()
x.create_doubly_linkedList([1,2,3,4,5,6,7,8,9])
x.Travarsed()
print('\n')

x.delete_head()
x.delete_tail()
x.delete_val(2)
x.insert_head(23)
x.insert_val(25,3)
print()
print("\nAfter deletions and insertions:")
x.Travarsed()
print()
print("\nAfter inserting 6 after 4:")
x.insert_val(6,4)
x.Travarsed()





