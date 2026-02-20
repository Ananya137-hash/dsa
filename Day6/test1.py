#create a car class with brand and model then create an instance of this class

class Car:
    #brand="Hyundai"
    #Model="Elantra"
    
    #write a method
    def __init__(self,brand,model): #brand& model are user giving parameters
        self.brand=brand # instance variable or attribute
        self.model=model # instance variable 
#self.brand is an inner class veriable which is used to access the brand of the car
#self.model is an inner class variable which is used to access the model of the car
    
    #adding more functionalitiees
    def full_name(self): #method to return full name of car
        return  f"{self.brand} {self.model}"
    
    
    
    
    

# making object of car class
my_car=Car("Hyundai","Elantra") # creating an instance of Car

print(my_car.brand, my_car.model) # accessing attribute of class
# Output: Hyundai Elantra

my_car2=Car("Kia","Seltos")
print(my_car2.brand, my_car2.model) # accessing attribute of class
print(my_car2.full_name()) # accessing method of class

#we make a generalization about cars , all cars have a brand and a model we can add that into classes 