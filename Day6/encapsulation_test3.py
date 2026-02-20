#modify the car class to encapsulate the brand attribute , making it private , and provide a getter method for it
# By ussing getter method "get_<method name>"
class Car:
    
    def __init__(self,brand,model,Type):
        self.__brand=brand #using "__" to make the brand private {encapsulation}
        self.model=model
        self.Type=Type
        
    def get_brand(self): #getter method for brand
        return self.__brand + "!" # we can access the private attribute through this method calling 

    def full_name(self): 
        return f"{self.__brand} {self.model} {self.Type}" #"__brand" we can acces that inner of class but not in outside
    
class ElectricCar(Car): #inheriting from Car class
    def __init__(self, brand, model, Type, battery_size): 
        super().__init__(brand, model, Type) #calling the constructor of the parent class
        self.battery_size = battery_size #battery size of the electric car
         

    def full_name(self): #overriding the full_name method
        return f"{self.get_brand()} {self.model} {self.Type} {self.battery_size}kWh" 

my_tesla=ElectricCar("Tesla","Model S","Sedan",100) #making a object

#print(my_tesla.__brand)  # trying to access private attribute will raise an AttributeError
print(my_tesla.get_brand()) # accessing getter method of Car class


print(my_tesla.full_name()) # accessing method of ElectricCar class

#using isinstance() to check the type of object 
print(isinstance(my_tesla, ElectricCar)) # True
print(isinstance(my_tesla, Car))          # True