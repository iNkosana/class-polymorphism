# Base class
class Superhero:
    def __init__(self, name, power, strength):
        self.name = name
        self.power = power
        self.strength = strength

    def introduce(self):
        return f"I am {self.name}, and my power is {self.power}!"

    def use_power(self):
        return f"{self.name} uses {self.power} with strength {self.strength}!"

# Subclass - demonstrates inheritance and polymorphism
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, strength, flight_speed):
        super().__init__(name, power, strength)
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} flies at {self.flight_speed} km/h while using {self.power}!"

# Create objects
hero1 = Superhero("ShadowStrike", "Invisibility", 80)
hero2 = FlyingSuperhero("SkyBlaze", "Fire Flight", 90, 500)

# Use methods
print(hero1.introduce())
print(hero1.use_power())

print(hero2.introduce())           # Inherited method
print(hero2.use_power())           # Overridden method (polymorphism)
