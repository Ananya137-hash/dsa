# Object-Oriented Programming

- Object-oriented programming (OOP) is a programming paradigm that uses "objects" to represent data and methods to manipulate that data.
- OOP is based on several key concepts, including encapsulation, inheritance, and polymorphism.
- In OOP, classes are used to define the blueprint for objects, and objects are instances of classes.
- OOP allows for code reuse, modularity, and easier maintenance of complex software systems.

- __init__: The constructor method used to initialize objects of a class. It is called when an object is created and can take parameters to set the initial state of the object.

- @property: A decorator that allows a method to be accessed like an attribute 'print(<object>.<method>)'. It is used to define getter methods for private attributes. by define 'self.__<attribute_name>' in the getter method (constructor) that allows controlled access to private attributes.we can read the private attribute through this method calling ,but dont change it by assigning a new value.

- @staticmethod: A decorator that defines a static method within a class. Static methods do not require an instance of the class to be called and cannot access instance-specific data. They are often used for utility functions that are related to the class but do not require access to instance attributes.
