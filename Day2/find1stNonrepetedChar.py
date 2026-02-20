input_string = "ananyaey"

for char in input_string:
    print(char)
   # if input_string.index(char) == input_string.rindex(char):
    if(input_string.count(char) == 1): # Check if the character appears only once
        print(f"The first non-repeated character is: {char}")
   
        break

