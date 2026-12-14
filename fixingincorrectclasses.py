class Car:
    def __init__(self, model, horsepower):
        self.model = model
        self._horsepower = horsepower
        print(f"New Car: {self.model} ({self.horsepower} horsepower)")

    @property
    def horsepower(self):
        return self._horsepower

    def __add__(self, other):
        if not isinstance(other, Car):
            return NotImplemented
        return self.horsepower + other.horsepower

    def race(self):
        print(f"The {self.model} races as fast as it can!")


class Truck(Car):
    pass


if __name__ == "__main__":
    model_t = Car("Model T", 20)
    model_t.race()

    print()

    mitsubishi_minicab = Truck("Mitsubishi Minicab", 50)
    mitsubishi_minicab.race()
