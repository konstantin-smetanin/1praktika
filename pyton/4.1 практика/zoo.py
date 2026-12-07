class Animal:
    def __init__(self, name, weight):
        if type(self) is Animal:
            raise TypeError("Нельзя создать экземпляр абстрактного класса Animal")
        self.name = name
        self.weight = weight
    def sound(self):
        raise NotImplementedError("Метод sound() должен быть переопределён в наследнике")
    def food_per_day(self):
        raise NotImplementedError("Метод food_per_day() должен быть переопределён в наследнике")
    def describe(self):
        return f"{self.name}: {self.sound()}"
class Lion(Animal):
    def sound(self):
        return "Р-р-р"
    def food_per_day(self):
        return self.weight * 0.05
class Parrot(Animal):
    def sound(self):
        return "Привет!"
    def food_per_day(self):
        return self.weight * 0.10
class Zoo:
    def __init__(self):
        self._animals = []   
    def add(self, animal):
        if not isinstance(animal, Animal):
            raise TypeError("Можно добавлять только животных (наследников Animal)")
        self._animals.append(animal)
    def sounds(self):
        return [a.describe() for a in self._animals]
    def total_food(self):
        return sum(a.food_per_day() for a in self._animals)
    def __len__(self):
        return len(self._animals)
