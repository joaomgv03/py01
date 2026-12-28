class Plant:
    def __init__(self, name: str, height: float, days: int,
                 growth_rate: float = 1.0) -> None:
        self._name = name
        self._height = 0.0
        self._days = 0
        self._growth_rate = growth_rate
        self.set_height(height)
        self.set_age(days)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, days: int) -> bool:
        if days < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._days = days
        return True

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._days} days old")

    def grow(self) -> None:
        self.set_height(round(self._height + self._growth_rate, 1))

    def age(self) -> None:
        self.set_age(self._days + 1)


def update_height(plant: Plant, height: float) -> None:
    if plant.set_height(height):
        print(f"Height updated: {plant.get_height()}cm")
    else:
        print("Height update rejected")


def update_age(plant: Plant, days: int) -> None:
    if plant.set_age(days):
        print(f"Age updated: {plant.get_age()} days")
    else:
        print("Age update rejected")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10, 0.8)
    print("Plant created: ", end="")
    rose.show()
    print()
    update_height(rose, 25.0)
    update_age(rose, 30)
    print()
    update_height(rose, -5.0)
    update_age(rose, -10)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_garden_security()
