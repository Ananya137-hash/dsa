#inheritance 
class Car:
    
    def __init__(self,brand,model,Type):
        self.brand=brand
        self.model=model
        self.Type=Type

    def full_name(self):
        return f"{self.brand} {self.model} {self.Type}"
    
class ElectricCar(Car): #inheriting from Car class
    def __init__(self, brand, model, Type, battery_size): #constructor for ElectricCar
        super().__init__(brand, model, Type) #calling the constructor of the parent class
        self.battery_size = battery_size #battery size of the electric car
         

    def full_name(self):
        return f"{self.brand} {self.model} {self.Type} {self.battery_size}kWh"

my_tesla=ElectricCar("Tesla","Model S","Sedan",100)
print(my_tesla.model) # accessing method of ElectricCar class
print(my_tesla.full_name()) # accessing method of ElectricCar class