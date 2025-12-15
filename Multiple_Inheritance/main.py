print("--- 2. Multiple Inheritance ---")

class Swimmer:
    def can_swim(self):
        return "Can swim."

class Runner:
    def can_run(self):
        return "Can run."

class Triathlete(Swimmer, Runner):
    def __init__(self, name):
        self.name = name
    
    def check_skills(self):
        return f"{self.name}: {self.can_swim()} {self.can_run()}"

triathlete = Triathlete("Venice")
print(triathlete.check_skills())
print("-" * 30)