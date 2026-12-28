class Plant:
    name: str = ""
    height: int = 0
    days: int = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")


def ft_garden_data() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.days = 30

    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.height = 80
    sunflower.days = 45

    cactus = Plant()
    cactus.name = "Cactus"
    cactus.height = 15
    cactus.days = 120

    print("=== Garden Plant Registry ===")
    for plant in [rose, sunflower, cactus]:
        plant.show()


if __name__ == "__main__":
    ft_garden_data()
