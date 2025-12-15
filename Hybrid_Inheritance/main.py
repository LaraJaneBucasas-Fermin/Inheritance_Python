print("--- 4. Hierarchical Inheritance ---")
class Animal:
    """Parent Class"""
    def __init__(self, name):
        self.name = name
    
    def breathe(self):
        return f"{self.name} is breathing."


class Dog(Animal):

    def bark(self):
        return f"{self.name} barks loudly."

class Cat(Animal):
    def meow(self):
        return f"{self.name} meows softly."

# Example usage
dog = Dog("KwangSoo")
cat = Cat("Mingming")
print(dog.breathe())
print(dog.bark())
print(cat.breathe())
print(cat.meow())
print("-" * 30)