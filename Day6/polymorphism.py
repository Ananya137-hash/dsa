#demostrate polymorphism by defining a method _fuel_type in both car and electric car classes, but  with different behaviour
class Car:
    total_cars=0 #class variable to keep track of total cars

    def __init__(self,brand,model,Type):
        self.__brand=brand
        self.model=model
        self.Type=Type
        Car.total_cars += 1 #incrementing the class variable

    def get_brand(self): #getter method for brand
        return self.__brand + "!" # we can access the private attribute through this method calling 

    def full_name(self): #overriding the full_name method
        return f"{self.__brand} {self.model} {self.Type}"

    def _fuel_type(self):
        return "Petrol"
    

class ElectricCar(Car):
    def __init__(self, brand, model, Type, battery_size):
        super().__init__(brand, model, Type)
        self.battery_size = battery_size

    def _fuel_type(self): #overriding the _fuel_type method 
        return "Electric charge"

my_tesla=ElectricCar("Tesla","Model S","Sedan",100) #making a object
safari=Car("Tata","Model x","SUV") #making a object
Car("Hyundai","Model z","Hatchback") #making a object

print(my_tesla.full_name() + " " + my_tesla._fuel_type()) # accessing method of ElectricCar class
#print(safari.get_brand() + " " + safari._fuel_type()) # accessing method of Car class

#accessing class variable , we cann't access that using object 
print(Car.total_cars)


 