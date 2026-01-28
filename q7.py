class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    
    def __init__(self, make, model, year):
        """
        The __init__ method is the constructor that initializes new Car objects.
        It runs automatically when a new Car is created.
        """
        # Initialize the attributes with values passed during object creation
        self.make = make    # Store the car's make (e.g., Toyota)
        self.model = model  # Store the car's model (e.g., Corolla)
        self.year = year    # Store the car's year (e.g., 2020)
    
    def describe_car(self):
        """
        This method prints information about the car in "Year Make Model" format.
        self.make, self.model, and self.year access the object's attributes.
        """
        # Print in "Year Make Model" format as specified
        print(f"{self.year} {self.make} {self.model}")


# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

print("Task 2: Creating and describing a car")
# Create a Car object with specified attributes
my_car = Car("Toyota", "Corolla", 2020)

# Call the describe_car method on the object
my_car.describe_car()