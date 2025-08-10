# Base class (optional for structure)
class Vehicle:
    def move(self):
        pass  # Placeholder for subclasses

# Subclasses with different move() behaviors
class Car(Vehicle):
    def move(self):
        print("The car is driving on the road.")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing across the sea.")

class Bike(Vehicle):
    def move(self):
        print("The bike is pedaling down the trail.")

# Create a list of vehicles
vehicles = [Car(), Plane(), Boat(), Bike()]

# Call move() on each (demonstrating polymorphism)
for v in vehicles:
    v.move()
