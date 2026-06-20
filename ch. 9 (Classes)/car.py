class Car:
    '''A simple attempt to represent a car'''
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        '''Return a neatly formatted descriptive name'''
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
    def read_odometer(self):
        '''Print a statement showing the car's mileage'''
        print(f"This car has {self.odometer_reading} miles on it")

    def update_odometer(self, milage):
        '''Set the odometer reading to the given value'''
        if milage >= self.odometer_reading:
            self.odometer_reading = milage
        else:
            print("You cant roll back an odometer")

    def increment_odometer(self, miles):
        '''Add the given amount to the odometer reading'''
        self.odometer_reading += miles


class Battery:
    """A simple attempt to model a battery for an electric car"""
    def __init__(self, battery_size = 40):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"This car has {self.battery_size}-kWh battery")

    def get_range(self):
        """Prints a statement about the range this battery provides"""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go about {range} miles on a full charge")

    def upgrade_battery(self):
        if self.battery_size < 65:
            self.battery_size = 65


class ElectricCar(Car):
    """Represent aspects of electric vehicles"""
    def __init__(self, make, model, year):
        """Initialize attributes of the parent class"""
        super().__init__(make, model, year)
        self.battery = Battery()


##### Instances #####

my_car = ElectricCar("Tesla", "CyberTruck", 2022)
print(my_car.get_descriptive_name())
my_car.battery.describe_battery()
my_car.battery.get_range()

my_car.battery.upgrade_battery()
print('\n# Battery upgraded\n')
my_car.battery.describe_battery()
my_car.battery.get_range()