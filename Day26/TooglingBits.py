#Toggling Bits Using Bitwise XOR

def tooglingBits(n):
              if n==0: return 0 
              bit=n.bit_length()
               
              # Create a mask of 1s equal to the bit length of n
              mask=(1<<bit)-1

              return n ^ mask

n=int(input('enter a positive integer num-'))
print('Output :',tooglingBits(n))

