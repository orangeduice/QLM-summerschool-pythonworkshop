class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius  # underscore = "internal use"
    # Property to get and set temperature in Celsius
    # Using a property allows us to add validation logic
    @property
    def celsius(self):
        return self._celsius

    # Setter for the property
    # This allows us to set the temperature while checking for validity
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value


if __name__ == "__main__":
    temp = Temperature(25)
    print(temp.celsius)  # 25
    temp.celsius = -300  # raises ValueError