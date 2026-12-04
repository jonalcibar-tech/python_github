# The output is almost identical to the subject example except when
# plants age, because my program considers that when a plant ages it
# autommaticly grows in function of it's  _growth:rate value

class Plant:
    def __init__(self, name: str, height: float = 0, age: int = 0,
                 growth_rate: int = 0, grow_call: int = 0, age_call: int = 0,
                 show_call: int = 0) -> None:
        self.name = name
        self._height = height
        self._age = age
        self._growth_rate = growth_rate
        self._grow_call = grow_call
        self._age_call = age_call
        self._show_call = show_call

    # set:height, set_age, get_height get_age not used in program but
    # subject requests to start "ENHANCE your classes from the
    # previous exercise to display... to ENHANCE is not to CHANGE
    def set_height(self, height: float = 0.0) -> float:
        if height >= 0:
            self._height = height
            print(f"{self.name} height updated: {self._height}cm")
            return (self._height)
        else:
            self._height = 0.0
            print("Error, height can't be negative. Set to 0.0")
            return (0.0)

    def set_age(self, age: int) -> int:
        if age >= 0:
            self._age = + age
            return (self._age)
        else:
            print("Error, age can't be negative")
            return (0)
        self._age_call += 1

    def get_height(self) -> None:
        print(f"{self.name} height: {round(self._height, 1)}cm")

    def get_age(self) -> None:
        print(f"{self.name} age: {self._age} days old")

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")
        self._show_call += 1

    def age(self, days: int) -> None:
        self._age = Plant.set_age(self, self._age + days)
        # plant grows when aged
        self.grow(days * self._growth_rate)
        self._age_call += 1

    def grow(self, size: float = 0) -> None:
        self._height = self.set_height(size + self._height)
        self._grow_call += 1

    @staticmethod
    def older_than_year(days: int) -> None:
        if days > 365:
            print(f"Is {days} days more than a year? -> True")
        else:
            print(f"Is {days} days more than a year? -> False")

    def garden_statistics(self) -> None:
        print(f"[statistics for {self.name}]")
        print(f"Stats: {self._grow_call} grow, {self._age_call} age, "
              f"{self._show_call} show")
        print(f"{self._shade_call} shade") if isinstance(self, Tree) else None


class Flower(Plant):
    def __init__(self, name: str, height: float = 0,
                 age: int = 0, color: str = "", bloom: bool = False) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = bloom

    def bloom(self) -> None:
        self._bloom = True

    def show(self) -> None:
        super().show()
        print(f"Color : {self._color}")
        if self._bloom:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


# by subject a seed is itself a Flower therefore a Plant, so we
# update the seeds_number value (means seeds that
# Seed(Flower(Plant))) which is icreases by SEEDS_PER_BLOOM constant
class Seed(Flower):
    def __init__(self, name: str, height: float = 0,
                 age: int = 0, color: str = "", bloom: bool = False,
                 seeds_number: int = 0) -> None:
        super().__init__(name, height, age, color, bloom)
        self._seeds_number = seeds_number

    def get_seeds_number(self) -> int:
        return (self._seeds_number)

    def bloom(self, SEEDS_PER_BLOOM: int = 0) -> None:
        super().bloom()
        # when blooming SEEDS_PER_BLOOM seeds are creatded.
        # New seeds are of course 0 age 0 height seeds
        for i in range(SEEDS_PER_BLOOM):
            new_seed = Flower(self.name, self._height, color=self._color)
            plants.append(new_seed)
        self._seeds_number += SEEDS_PER_BLOOM

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds_number}")


class Tree(Plant):
    def __init__(self, name: str, height: float = 0, age: int = 0,
                 trunk_diam: float = 0, shade_call: int = 0) -> None:
        super().__init__(name, height, age)
        self._trunk_diam = trunk_diam
        self._shade_call = shade_call

    def shade(self) -> None:
        if self._trunk_diam and self._height:
            print(f"Tree {self.name} now produces a shade of "
                  f"{round(self._height, 1)}cm long and "
                  f"{round(self._trunk_diam, 1)}cm wide.")
            self._shade_call += 1
        else:
            print(f"Tree {self.name} produces no shade")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {round(self._trunk_diam, 1)}cm")


class Anonymous(Plant):
    def __init__(self, name: str = "Anonymous", height: float = 0,
                 age: int = 0) -> None:
        super().__init__(name, height, age)


# creating the Plant list outsideDeclare the list directly inside
# the class body, outside of any methods. Every instance of the
# parent class and all subclasses will read and modify the
# exact same list in memory.
plants: list[Plant] = []


def main() -> None:

    plant1 = Flower("Rose", 15.0, 10, "red", False)
    plant2 = Tree("Oak", 200.0, 365, 5.0)
    plant3 = Seed("Sunflower", 80.0, 45, "yellow", False)
    plant4 = Anonymous("Unknown plant")
    plants.append(plant1)
    plants.append(plant2)
    plants.append(plant3)
    plants.append(plant4)
    SEEDS_PER_BLOOM = 42
    print("=== Garden statistics")
    print("=== Check year-old ===")
    Plant.older_than_year(30)
    Plant.older_than_year(400)
    for i in plants:
        if isinstance(i, Flower) and not (isinstance(i, Seed)):
            print("=== Flower")
            i.show()
            i.garden_statistics()
            print(f"[asking the {i.name} to grow and bloom]")
            i.grow(8.0)
            i.bloom()
            i.show()
            i.garden_statistics()
        if isinstance(i, Tree):
            print("=== Tree")
            i.show()
            i.garden_statistics()
            print(f"[asking the {i.name} to produce shade]")
            i.shade()
            i.garden_statistics()
        if isinstance(i, Seed):
            print("=== Seed")
            i.show()
            print(f"[make {i.name} grow, age and bloom")
            i.grow(30)
            i.age(20)
            i.bloom(SEEDS_PER_BLOOM)
            i.show()
            i.garden_statistics()
        if isinstance(i, Anonymous):
            print("=== Anonymous")
            i.show()
            i.garden_statistics()


if __name__ == "__main__":
    main()
