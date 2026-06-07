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

def main():
    print("=== Garden Plant Security ===")
    print("Plant created: ", end="")
    rose = Plant("rose", 15.0, 10)
    rose.show()
    print(sep = "")
    rose.set_height(25.0)
    rose.set_age(30)
    print(sep = "")
    try:
        rose.set_height(-5.0)
    except ValueError as e:
        print(e)
    try:
        rose.set_age(-10)
    except ValueError as e:
        print(e)
    print(sep = "")
    print("current state: ", end="")
    rose.show()

if __name__ == "__main__":
    main()