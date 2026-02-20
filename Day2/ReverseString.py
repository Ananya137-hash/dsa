intput_string=str(input("Enter a string: "))

reversed=" "

for char in intput_string:
    reversed=char+reversed # Add each character in front of the reversed string
   # print(reversed)
print("The reversed string is:", reversed)