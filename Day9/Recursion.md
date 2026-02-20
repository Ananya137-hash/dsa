# Recursion 
- Recursion is a programming technique where a function calls itself in order to solve a problem.
- It can be used to solve problems that can be broken down into smaller, similar subproblems.
- A recursive function typically has a base case that stops the recursion and a recursive case that continues the recursion.

def func(n):
    if n == 0:   (// Base case or give condition to stop )
        return 0
    else:
        return n + func(n-1) // calling the function recursively
func()