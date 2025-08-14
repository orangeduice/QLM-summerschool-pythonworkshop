class Car:
    # Class attribute: same for all cars
    wheels = 4

    # Runs when a new instance of Car is created
    def __init__(self, brand, color):
        self.brand = brand      # instance attribute
        self.color = color      # instance attribute
        self.speed = 0          # instance attribute

    # User-defined method to accelerate the car
    # 'self' refers to the instance of the class
    def accelerate(self, amount):
        self.speed += amount
        print(f"{self.brand} is now going {self.speed} km/h.")

    def brake(self):
        self.speed = 0
        print(f"{self.brand} has stopped.")


if __name__ == "__main__":
    # Using the class
    my_car = Car("Tesla", "red")
    print(f"My car has {my_car.wheels} wheels.")
    # Running methods on the object is done using the dot notation
    my_car.accelerate(30)
    my_car.brake()