from restaurants import Restaurant, IceCream
# Creating Instances

my_restaurant = Restaurant("Rouhdar", "Indian")

print("Restaurant name: "+my_restaurant.restaurant_name)
print("Cuisine: "+my_restaurant.cuisine_type+"\n")

my_restaurant.describe()
my_restaurant.open()
print('Served: ',my_restaurant.served)

restaurant2 = Restaurant("Cumin", "Arabic")
restaurant2.describe()
restaurant2.open()
restaurant2.served = 9
restaurant2.read_served()

restaurant3 = Restaurant("Fren", "Italiyano")
restaurant3.describe()
restaurant3.set_served(14)
restaurant3.read_served()


# IceCream Instance

ice = IceCream("CumIce","")
ice.flavours.extend(["Vanilla", "Choco", "Burbon"]) # the extend() function is used to add multiple values to the list at a time
ice.displayFlavours()
ice.open()
ice.set_served(69)
ice.read_served()
ice.describe()