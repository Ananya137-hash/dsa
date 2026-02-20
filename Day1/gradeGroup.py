grade=int(input("Enter your grade: "))
if(grade>100 or grade<0):
              print("Invalid grade")
              exit()

if grade >= 90:
    print("You are in the A group.")
elif grade >= 80:
    print("You are in the B group.")
elif grade >= 70:
    print("You are in the C group.")
else:
    print("You are in the D group.")

    