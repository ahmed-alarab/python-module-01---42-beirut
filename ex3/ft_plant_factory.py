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
    print("=== Garden Plant Registry ===")
    rose = Plant("rose", 25.0, 30)
    print("Created: ", end="")
    rose.show()
    oak = Plant("oak", 200.0, 365)
    print("Created: ", end="")
    oak.show()
    cactus = Plant("cactus", 5.0, 90)
    print("Created: ", end="")
    cactus.show()
    sunflower = Plant("sunflower", 80.0, 45)
    print("Created: ", end="")
    sunflower.show()
    fern = Plant("fern", 15.0, 120)
    print("Created: ", end="")
    fern.show()


if __name__ == "__main__":
    main()
