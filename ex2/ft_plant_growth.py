class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(self.name.capitalize() + ": ", end="")
        print(self.height, "cm, ", self.age, "days old")

    def grow(self, growth: int) -> None:
        self.height += growth

    def age_method(self, days: int) -> None:
        self.age += days

def main():
    print("=== Garden Plant Growth ===")
    rose = Plant("rose", 2.0, 120)
    rose.show()
    bef_grow = rose.height
    x = range(1, 8)
    for n in x:
        print("=== Day ", n, " ===", sep="")
        rose.grow(0.6)
        rose.age_method(1)
        print(rose.name.capitalize(), ": ", round(rose.height, 1), "cm, ",rose.age, " days old", sep="")
    print("Growth this week: ", round(rose.height - bef_grow, 1), "cm", sep="")    
    
if __name__ == "__main__":
    main()