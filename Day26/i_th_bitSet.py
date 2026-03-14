
def Bitset(n,i):
              
              if n==0:
                      return False
              
              
                      
              mask= (1<<i)|n

              return mask 



n=int(input('enter a positive integer num-'))
i=2
print('Output :',Bitset(n,i))