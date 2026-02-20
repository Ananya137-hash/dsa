def check_freq(n,m):
        freq_map = {}
        
        for num in m:
            
            if 0<=num<=10:
                for i in n:
                    if num==i:
                        if num in freq_map:
                            freq_map[num]+=1
                        else:
                            freq_map[num]=1
                    i+=1
                
            else:
                continue
            
            num+=1
                

        return freq_map
# using hashing in list DS
def use_hashing(n,m):
    hash_list=[0]*11 # make a hash table for numbers 0 to 10
    for num in n:
        hash_list[num]+=1 # Increment the count for each number in n
    for num in m:
        if num>0 and num<11:
            print(f"{num} occurs in n {hash_list[num]} times")
                       
# using dictionary for hashing 
def use_dict_hashing(n,m):
    hash_map={}
    for num in n:
        hash_map[num]=hash_map.get(num,0)+1 # Use get to simplify the code
        
    for num in m:
        if num in hash_map:
            print(f"{num} occurs in n {hash_map[num]} times")
        else:
            print(f"{num} occurs in n 0 times")
    
    
    
n=[5,6,7,7,1,9,1,9,10,5,1,10]
m=[1,5,10,15,2,20]
use_hashing(n,m)

#print(check_freq(n,m))
print(use_dict_hashing(n,m))