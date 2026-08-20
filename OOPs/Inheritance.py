# INheritance-  Parent class(Base class) contains common,shared features
# child class -(derived class) inherites everyything from the parent 
#
class Animal:
    def __init__(self,name:str,age:int):

        print("ints animal init")
        self.name=name
        self.age=age

    def eat(self):
        print("I am eating ")

    def sleep(self):
        print("I am sleeping")

class Dog(Animal):
    def __init__(self, name:str, age:int ,bread:str):

        super().__init__(name, age)  # which is calling the parents classes _intit_ , so their attributes inherited
        self.bread=bread
        print("its dog init")

    def bark(self):
        print("I am barking")

    def display(self):
        print(f"Name is {self.name} and age is {self.age} and dogs bread is {self.bread}")


dog=Dog("tommy",5,"sprenzz")
dog.display()