#N=8 and arr = [4,5,0,1,9,0,5,0]. 
#Input :8  – Value of N [4,5,0,1,9,0,5,0] – Element of arr[O] to arr[N-1],While input each element is separated by newline

#Output:4 5 1 9 5 0 0 0

def choclatePackets(choc):
        n=len(choc)
        if n<=1:
              
        
            return 
        i=0
        
        while i<n:
              if i==n:
                    return
              if choc[i]==0:
                    
                    break
              i+=1
        j=i+1
        while(j<n):
            if choc[j]!=0:
                choc[i],choc[j]=choc[j],choc[i]
                i+=1
            j+=1
                    
        return choc

                          
choc=[4,5,0,1,9,0,5,0]
print(choclatePackets(choc))









