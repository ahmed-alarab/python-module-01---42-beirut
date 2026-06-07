class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

        def display_stats(self, plant_name: str) -> None:
            print("[statistics for " + plant_name + "]", sep="")
            print("Stats: " + str(self.grow_count) + " grow, " + str(self.age_count) + " age, " + str(self.show_count) + " show")

    def __init__(self, name: str, height: float, age: int) -> None:
        if height < 0:
            raise ValueError("Height cannot be negative")
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.name = name
        self.height = height
        self.age = age
        self.stats = self.Stats()

    def show(self) -> None:
        print(self.name.capitalize() + ": ", end="")
        print(self.height, "cm, ", self.age, "days old")
        self.stats.show_count += 1

    def grow(self, growth: int) -> None:
        if growth < 0:
            raise ValueError("Growth cannot be negative")
        self.stats.grow_count += 1

    def age_method(self, days: int) -> None:
        if days < 0:
            raise ValueError("Days cannot be negative")
        self.stats.age_count += 1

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

    @staticmethod
    def check_year_old(days: int) -> bool:
        return days >= 365

    @classmethod
    def anonymous(cls):
        return cls("unknown", 0.0, 0)

class Flower(Plant):
    class Seed(Flower):
        def __init__(self, name: str, height: float, age: int, color: str) -> None:
            super().__init__(name, height, age, color)
            self.seed_count = 0

        def show(self) -> None:
            super().show()
            print("Seed count: ", self.seed_count)
    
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
    def __init__(self, name: str, height: float, age: int, trunk_diameter: float, produce_shade_nb: int) -> None:
        print("=== Tree", sep="")
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.produce_shade_nb = produce_shade_nb

    def show(self) -> None:
        super().show()
        print("Trunk diameter: ", self.trunk_diameter, "cm")

    def produce_shade(self) -> None:
        print("[asking the " + self.name + " to produce shade]", sep="")
        print("Tree " + self.name.capitalize() + " now produces a shade of " + str(self.height) + "cm long and " + str(self.trunk_diameter) + "cm wide.")
        self.produce_shade_nb += 1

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
    print("=== check year old")
    print("is 30 days more than a year? ->", Plant.check_year_old(30))
    print("is 400 days more than a year? ->", Plant.check_year_old(400))
    print(sep="")
    rose = Flower("rose", 25.0, 30, "red")
    rose.show()
    oak = Tree("oak", 200.0, 365, 50.0)
    oak.show()
    carrot = Vegetable("carrot", 15.0, 60, "august", 80)
    carrot.show()

if __name__ == "__main__":
    main()