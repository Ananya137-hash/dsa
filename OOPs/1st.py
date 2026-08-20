# Everything in the real world is an object -OOP brings that thinking into code
# Code is organized into classes , making it clean and structured 
#Easier to debug , extend , and maintain large applications
#buit on 4 core pillers:=> Encapsuations, Inheritance, Ploymorphism, Abstruction

class Students: # student is a class/bluprint / or a template for creating an object


    # Attributes
    name=""    #these are "Attributes" , or , veriables inner the class
    age=0
    gender=""   # u can remove this attributes ,cause in "set_info()" we creates these attributes self.name = ,etc

# Methods-

# --Constructor / Initializer 
    def __init__(self, name:str, age:int, gender:str ) -> None:
        self.name=name
        self.age=age  #these are attributes
        self.gender=gender     
        print("This is a Intializer")


        pass




# Making a function for set the name ,age ,gender - for not to set everytime like  s1.name=

    def set_input(self):
        self.name=input("enter your name:")
        self.age=int(input("enter ur age :"))
        self.gender = input("enter your gender= ") 
    # Or other way i can write /or take input by Peramitarized func
    
    def set_info(self,name:str,age:int,gender:str):
        self.name=name
        self.age=age
        self.gender=gender     #this all info will set in constructor / intializer, thus no need to run this function explicitly ''' 
                
    # fuctions -inner class => These are called 'Methods'
    def display(self) :   

        print( "this is a display fuction , which is a  Method in a class ")
        # or printing details from attributes

        print(f"My name is {self.name} , age is {self.age} , gender is {self.gender} ")

        #print(f"self= {self}")  # it will print the address of s1, if s1 call this fun

    # if write a function which is returning something--
    def get_age(self) ->int :
        return self.age


s1=Students("ananya",22,"female") # s1 is an object
#before printing those , set the names 
#s1.name='anaya'
#s1.age=23
#s1.gender='female'

#print(s1.set_input()) 

#print(s1.set_info("Jana", "23" ,"Male")) # giving input by peramitarized way 

print(s1.display())
#print(s1.name)
#print(s1.age)
#print(s1.gender)

s2=Students("JANA",23,"Male")
print(s2.age)