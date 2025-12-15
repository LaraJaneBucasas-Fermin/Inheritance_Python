print("--- 3. Multilevel Inheritance ---")
class Vehicle:
    def travel(self):
        return "Travels on a path"

class Car(Vehicle):
    def drive(self):
        return "Drives on a road"

class SportsCar(Car):
    def race(self):
        return f"A SportsCar {self.travel()} and {self.drive()} for a race."

sports_car = SportsCar()
print(sports_car.race())
print("-" * 30)