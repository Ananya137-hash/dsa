#check a string is palindrom or not

def is_palindrome(str):
              n=len(str)
              lft=0
              rt=n-1
              while rt>=lft:
                      if str[lft]==str[rt]:
                              lft+=1
                              rt-=1
                      else: return False

              return True

def checkPalindrome(str,left,right):
              if left>=right:
                      return True
              if str[left]!=str[right]:
                      return False
                            
              return checkPalindrome(str,left+1,right-1)

              








str="NITIN"
left=0
right=len(str)-1
print(checkPalindrome(str,left,right))
print(is_palindrome(str))