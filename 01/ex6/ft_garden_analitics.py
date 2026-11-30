class Plant:

    def __init__(self, name: str, plant_type: str = "",
                 height: float = 0, age: int = 0,
                 growth_rate: int = 0,
                 grow_call: int = 0, age_call: int = 0,
                 show_call: int = 0) -> None:
        self._name = name
        self._plant_type = plant_type
        self._height = height
        self._age = age
        self._growth_rate = growth_rate
        self._grow_call = grow_call
        self._age_call = age_call
        self._show_call = show_call

    def set_height(self, height: float = 0.0) -> float:
        if height >= 0:
            self._height = height
            # print(f"{self._name} height updated: {self._height}cm")
            return (self._height)
        else:
            print("Error, height can't be negative. Set to 0.0")
            return (0.0)

    def set_age(self, age: int) -> int:
        if age >= 0:
            self._age = + age
            return (self._age)
        else:
            print("Error, age can't be negative. Set to 0")
            return (0)
        self._age_call += 1

    def get_height(self) -> None:
        print(f"{self._name} height: {round(self._height, 1)}cm")

    def get_age(self) -> None:
        print(f"{self._name} age: {self._age} days old")

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, "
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
    def older_than_year(days):
        if days > 365:
            print (f"Is {days} days more than a year? -> True")
        else:
            print (f"Is {days} days more than a year? -> False")
    
    def garden_statistics(self):
        print(f"[statistics for {self._name}]")
        print(f"Stats: {self._grow_call} grow, {self._age_call} age, ", end=" ");
        print(f"{self._show_call} show" )
        if (self._plant_type) == "tree": print(f"{self._shade_call} shade")


class Flower(Plant):
    def __init__(self, name: str, plant_type: str = "", height: float = 0,
                 age: int = 0, color: str = "", bloom: bool = False) -> None:
        super().__init__(name, plant_type, height, age)
        self._color: str = color
        self._bloom: bool = bloom
        # self._seeds_number = 0

    def bloom(self) -> None:
        self._bloom = True
        # when blooming seeds are created, therefore new flowers
        new_flower = Seed(name = self._name, plant_type = self._plant_type)
        plants.append(new_flower)

    def show(self) -> None:
        Plant.show(self)
        print(f"Color : {self._color}")
        if self._bloom:
            print(f"{self._name} is blooming beautifully!")
            if (self._plant_type == "seed"): print(f"Seeds: {self._seeds_number}")
            # little stupid but here we are telling the function to print
            # not the flower seeds (none) but seeds_number in appended
            # new_flower, because the blooming flower has no seeds_number 
            # and newflower (last flower in plants[] list) is itself 
            # a flower and plant being a subclass of both of them. 
            #print(f"Seeds: {Seed.get_seeds_number(plants[len(plants)-1])}")
        else:
            print(f"{self._name} has not bloomed yet")
            print("Seeds: 0")


# by subject a seed is itself a Flower therefore a Plant, though seed numbers
# in a seed is ridiculous but subject says so.
class Seed(Flower):
    def __init__(self, name: str, plant_type: str = "", height: float = 0,
                 age: int = 0, color: str = "", bloom: bool = False,
                 seeds_number: int = 0) -> None:
        super().__init__(name, plant_type, height, age, color, bloom,)
        self._seeds_number = seeds_number

    def get_seeds_number(self) -> int:
        return(self._seeds_number)


class Tree(Plant):
    def __init__(self, name: str, plant_type: str = "",
                 height: float = 0, age: int = 0,
                 trunk_diam: float = 0, shade_call: int = 0) -> None:
        super().__init__(name, plant_type, height, age)
        self._trunk_diam = trunk_diam
        self._shade_call = shade_call

    def shade(self) -> None:
        if self._trunk_diam and self._height:
            print(f"Tree {self._name} now produces a shade of "
                  f"{round(self._height, 1)}cm long and "
                  f"{round(self._trunk_diam, 1)}cm wide.")
            self._shade_call += 1
        else:
            print(f"Tree {self._name} produces no shade")

    def show(self) -> None:
        Plant.show(self)
        print(f"Trunk diameter: {round(self._trunk_diam, 1)}")


class Anonymous(Plant):
    def __init__(self, name: str = "Anonymous", plant_type: str = "",
                 height: float = 0, age: int = 0) -> None:
        super().__init__(name, plant_type, height, age)
        Plant.show(self)

# ***********************************************************************
plants = [] #mantains plants external. can be modified by classes
def main() -> None:
    plant1 = Flower("Rose", "flower", 15.0, 10, "red", False)
    plant2 = Tree("Oak", "tree", 200.0, 365, 5.0)
    # plant3 = Plant("Cactus", "", -2, 90)
    plant4 = Seed("Sunflower", "seed", 80.0, 45, "yellow", False)
    # plant5 = Tree("Fern", "tree", 15.0, 120)
    #plant6 = Vegetable("Tomato", "vegetable", 5.0, 10, "April", 2.1, 0, 0.4761)
    plants = [plant1, plant2, plant4]
    print("=== Garden statistics")
    print("=== Check year-old ===")
    Plant.older_than_year(30)
    Plant.older_than_year(400)
    for i in plants:
        if(i._plant_type == "flower"):
            print("=== Flower")
            Flower.show(i)
            Plant.garden_statistics(i)
            print(f"[asking the {i._name} to grow and bloom]")
            Plant.grow(i, 8.0)
            Flower.bloom(i)
            Flower.show(i)
            Plant.garden_statistics(i)
        if(i._plant_type == "tree"):
            print("=== Tree")
            Tree.show(i)
            Plant.garden_statistics(i)
            print(f"[asking the {i._name} to produce shade]")
            Tree.shade(i)
            Plant.garden_statistics(i)
        if(i._plant_type == "seed"):
            print("=== Seed")
            Seed.show(i)
            print(f"[make {i._name} grow, age and bloom")
            Plant.grow(i, 30)
            Plant.age(i, 20)
            Flower.bloom(i)
            Seed.show(i)
            Plant.garden_statistics(i)






if __name__ == "__main__":
    main()



"""
ft_garden_analytics

Directory: ex6/
Files to Submit: ft_garden_analytics.py
Authorized: super(), print(), range(), round(), staticmethod(),
classmethod()

Enhance your classes from the previous exercise to display analytics. You will need to
handle complex data relationships, use nested components and inheritance chains.
Requirements:
• Create a static method for the Plant class that checks if a specific age given as a
parameter is older than a year.
• Create a class method that allows you to create an “anonymous” plant directly
when you do not yet have all the information.
• Create a Seed class that inherits from Flower, and holds the number of seeds once
the flower has bloomed. The show() method must be improved accordingly.
• Each Plant has an internal system, implemented as a nested class, that holds
statistical data: number of grow() calls, number of age() calls, number of show()
calls. Encapsulation is required, as well as a display function.
• Trees need an extra piece of statistical data: number of produce_shade() calls.
• Finally, create a unique function, not part of any class, that displays statistics for
any kind of plant.

Note: the decorator syntax is also accepted for static and class
methods

19

Code Cultivation Object-Oriented Garden Systems

Example:
$> python3 ft_garden_analytics.py
=== Garden statistics ===
=== Check year-old
Is 30 days more than a year? -> False
Is 400 days more than a year? -> True
=== Flower
Rose: 15.0cm, 10 days old
Color: red
Rose has not bloomed yet
[statistics for Rose]
Stats: 0 grow, 0 age, 1 show
[asking the rose to grow and bloom]
Rose: 23.0cm, 10 days old
Color: red
Rose is blooming beautifully!
[statistics for Rose]
Stats: 1 grow, 0 age, 2 show
=== Tree
Oak: 200.0cm, 365 days old
Trunk diameter: 5.0cm
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
0 shade
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
1 shade
=== Seed
Sunflower: 80.0cm, 45 days old
Color: yellow
Sunflower has not bloomed yet
Seeds: 0
[make sunflower grow, age and bloom]
Sunflower: 110.0cm, 65 days old
Color: yellow
Sunflower is blooming beautifully!
Seeds: 42
[statistics for Sunflower]
Stats: 1 grow, 1 age, 2 show
=== Anonymous
Unknown plant: 0.0cm, 0 days old
[statistics for Unknown plant]
Stats: 0 grow, 0 age, 1 show
"""