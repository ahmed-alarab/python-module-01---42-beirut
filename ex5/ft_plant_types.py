class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        if height < 0:
            raise ValueError("Height cannot be negative")
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(self.name.capitalize() + ": ", end="")
        print(self.height, "cm, ", self.age, "days old")

    def grow(self, growth: int) -> None:
        if growth < 0:
            raise ValueError("Growth cannot be negative")
        self.height += growth

    def age_method(self, days: int) -> None:
        if days < 0:
            raise ValueError("Days cannot be negative")
        self.age += days

    def set_height(self, height: float) -> None:
        if height < 0:
            raise ValueError("Height cannot be negative.\nUpdate failed.")
        self.height = height
        print("Height updated: ", self.height, "cm", sep="")

    def set_age(self, age: int) -> None:
        if age < 0:
            raise ValueError("Age cannot be negative.\nUpdate failed.")
        self.age = age
        print("Age updated: ", self.age, " days", sep="")
    def get_height(self) -> float:
        return self.height

    def get_age(self) -> int:
        return self.age

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        print("=== Flower", sep="")
        super().__init__(name, height, age)
        self.color = color

    def show(self) -> None:
        super().show()
        print("Color: ", self.color)
        print(self.name.capitalize() + " has not bloomed yet")

    def bloom(self) -> None:
        print("[asking the rose to bloom]", sep="")
        print(self.name.capitalize() + ": ", end="")
        print(" " + str(self.height) + "cm, " + str(self.age) + " days old", sep="")
        print("Color: " + self.color)
        print(self.name.capitalize() + " is blooming beautifully!")
        print(sep="")
    
class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_diameter: float) -> None:
        print("=== Tree", sep="")
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print("Trunk diameter: ", self.trunk_diameter, "cm")

    def produce_shade(self) -> None:
        print("[asking the " + self.name + " to produce shade]", sep="")
        print("Tree " + self.name.capitalize() + " now produces a shade of " + str(self.height) + "cm long and " + str(self.trunk_diameter) + "cm wide.")

class Vegetable(Plant):
    
    def __init__(self, name: str, height: float, age: int, harvest_season: str, nutrition_value: int) -> None:
        print("=== Vegetable", sep="")
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutrition_value = nutrition_value

    def show(self) -> None:
        super().show()
        print("Harvest season: ", self.harvest_season, sep="")
        print("Nutrition value: 0", sep="")

    def harvest(self) -> None:
        print("[make " + self.name + " grow and age for 20 days]")
        print(self.name.capitalize() + ": " + str((self.height+(2.1*20))) + "cm, " + str((self.age+20)) + " days old", sep="")
        print("Harvest season: " + self.harvest_season)
        print("Nutrition value: " + str(self.nutrition_value))

def main():
    print("=== Garden Plant Types ===")
    rose = Flower("rose", 25.0, 30, "red")
    rose.show()
    rose.bloom()
    oak = Tree("oak", 200.0, 365, 50.0)
    oak.show()
    oak.produce_shade()
    carrot = Vegetable("carrot", 15.0, 60, "august", 80)
    carrot.show()
    carrot.harvest()

if __name__ == "__main__":
    main()