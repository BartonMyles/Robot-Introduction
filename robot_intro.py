class Robot:
    def __init__(self, name: str, model: str, year: int):
        self.name = name
        self.model = model
        self.year = year

    def introduce(self) -> str:
        return f"Hello! I am {self.name}, a {self.model} model built in {self.year}."

    def abilities(self) -> str:
        return "I can walk, talk, assist with tasks, and learn new skills!"

    def __str__(self):
        return f"Robot(name={self.name}, model={self.model}, year={self.year})"


# Demo / Testing
if __name__ == "__main__":
    print("=== Robot Introduction ===")

    r1 = Robot("RoboMax", "XJ-900", 2024)
    r2 = Robot("HelperBot", "Assist-3000", 2022)

    print(r1.introduce())
    print(r1.abilities())
    print()
    print(r2.introduce())
    print(r2.abilities())
