#removing duplicates in an sorted array(in-place)

def duplicates(nums):
   freq_map={} #using hashing 
   n=len(nums)
   for i in range(0,n):
      freq_map[nums[i]]=0 #store the unique number of the list and value is 0 for every element

   j=0
   for k in freq_map: #k means the key , freq_map[key] -returns which value is stored in that key
      nums[j]=k
      j+=1
      
   return j

def optimal_solun(nums):
   siz=len(nums)
   if siz==1: return 1
   
   i=0
   j=i+1

   while(j<siz): #timecomplexity-O(N) , Space Comp=O(1) -no extra space was used here
      if(nums[j]!=nums[i]):
         i+=1
         nums[i],nums[j]=nums[j],nums[i]
      j+=1

   print(nums) #that changes happend in the array 

   return i+1
      
   
   
nums1=[1,1,1,1,1,2,2,2,3,4,4,7,9,9,10]
print("Number of unique elements in the array is:",optimal_solun(nums1)) #time comp=O(N) , SC- O(N)
