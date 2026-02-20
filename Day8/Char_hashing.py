def char_hash(s,q):
    hash_list=[0]*26 #for optimization we take 27 size list 
    for char in s:
        ascii_val=ord(char)-ord('a') #getting ascii value of char and mapping it to 0-25
        hash_list[ascii_val]+=1 
    
    for char in q:
        ascii_val=ord(char)-ord('a')
        if ascii_val<0 or ascii_val>25:
            print(f"{char} occurs in s 0 times")
        else:
            print(f"{char} occurs in s {hash_list[ascii_val]} times") #fetching pre stored values at hash table
    
    

s="azyxyyzaaaa"
q=["d","a","y","x","A","z"]
print(char_hash(s,q))