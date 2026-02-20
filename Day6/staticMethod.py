# static method is a method that belongs to the class rather than any object instance.
# It can be called on the class itself, rather than on instances of the class.


            # Main class And body 

class Car:
    total_cars=0 #class variable to keep track of total cars

    def __init__(self,brand,model,Type):
        self.__brand=brand
        self.__model=model
        self.Type=Type
        Car.total_cars += 1 #incrementing the class variable

    def get_brand(self): #getter method for brand
        return self.__brand + "!" # we can access the private attribute through this method calling 

    def full_name(self): #overriding the full_name method
        return f"{self.__brand} {self.__model} {self.Type}"

    def _fuel_type(self): #overriding the _fuel_type method
        return "Petrol"

    # Static method (its a decorator)
    @staticmethod
    def general_description(): #when use @staticmethod , don't need to create object to call this method
        return "Cars are vehicles that run on roads and are used for transportation."

    #creating a method ,which is used for read-only the instances not allowing to modify them
    @property 
    def model(self):
        return self.__model # we can read the private attribute through this method calling ,but dont change



              #inherited class
              
class ElectricCar(Car):
    def __init__(self, brand, model, Type, battery_size):
        super().__init__(brand, model, Type)
        self.battery_size = battery_size

    def _fuel_type(self): #overriding the _fuel_type method 
        return "Electric charge"






            #define objects and print their details

my_tesla=ElectricCar("Tesla","Model S","Sedan",100) #making a object
safari=Car("Tata","Model x","SUV") #making a object
Car("Hyundai","Model z","Hatchback") #making a object
Car("Kia","Model y","Hatchback") #making a object
print(my_tesla.general_description()) # accessing static method of ElectricCar class,objects can access it too

print(my_tesla.full_name() + " " + my_tesla._fuel_type()) # accessing method of ElectricCar class
print(my_tesla.general_description()) # accessing static method of Car class

#changing the description of any car
#safari.model=" Safari-2024 " # it can show error
#print(safari.model()) # accessing model method of Car class using object ,
print(safari.model)  # we can read the private attribute through this method calling(as a property),but dont change

print(safari.full_name() + " " + safari._fuel_type())

