# --find sum pairs ----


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


    def better_sol(self,target):
        my_set=set()

        temp=self.head
        result=[]

        while temp is not None:

            remaining=target - temp.val
            if remaining  in my_set:
                 result.append(list[remaining,temp.val])
                 
            my_set.add(remaining)
                 

            temp=temp.next


        return result

# optimal approach =--with out taking any extra space

    def optimal_sol(self,target):

        result=[]
        tail=self.head
        front=self.head
        while tail.next is not None:
             tail=tail.next

        

        while front is None and tail is not None and tail.val<front.val:

            sum= front.val + tail.val
            if sum==target:
                result.append(list[front.val,tail.val])
                tail=tail.prev
                front=front.next

            # time complexity -O(2n)/O(n)
            # space complexity- O(1)
            elif sum>target:

                    tail=tail.prev
            else:
                    front=front.next


        return result
    def Travarsed(self,head):
            
                    print("travarsing from head :",end=" ")
                    temp=head # self.head if we dont accsecpt head, coz its inside same class 
                    while temp:
            
                        print(temp.val , end=" ")
                        temp=temp.next
                    print( )

    
x=Solution()
#example 1
h1=x.create_doubly_linkedList([1,2,3,4,5,2,7,2,9])
x.Travarsed(h1)
print('\n')
print(x.optimal_sol(8))