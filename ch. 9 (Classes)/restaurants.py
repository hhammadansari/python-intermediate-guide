# Restaurant class
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type): # initilization
        self.restaurant_name = restaurant_name 
        self.cuisine_type = cuisine_type
        self.served = 0

    def describe(self):
        print(f"An {self.cuisine_type} {self.restaurant_name} Restaurant")

    def open(self):
        print("\nThe Restaurant is OPEN!\n")

    def set_served(self, serve):
        self.serve = serve
        self.served += serve
        return self.served # now that i have created read_served this line is not necessary
    
    def read_served(self):
        print(f'Served: {self.served}')


# Ice cream stand
class IceCream(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavours = []

    def displayFlavours(self):
        print("We have the following Flavours: ")
        for flavour in self.flavours:
            print(flavour)
    
    def describe(self):
        print(f"An {self.restaurant_name} IceCream Stand")