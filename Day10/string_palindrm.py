#check  a string is palindrom or not  using recursion 

def is_palindrome(s,strt,end):
    if strt>=end:  #base condition
        print("Is a palindrome")
        return True 

    if (s[strt].isalpha() == False):
        return is_palindrome(s,strt+1,end)
    if (s[end].isalpha() == False):
        return is_palindrome(s,strt,end-1)

    if (s[strt].lower()!=s[end].lower()):
        return False
    else:
        return is_palindrome(s,strt+1,end-1) 

    
# functions are call by - n times , so tm o(n)


string="abca$da$cba"

print(is_palindrome(string,0,len(string)-1))