pets=[]

print('Fill in the details. Type in the field of "Pet" done when done.')
while True:
    type=input('\nPet: ').title()
    if type=='Done':
        break
    pName=input('Name Given: ').title()
    owner=input('Your Name: ').title()

    pet={
        'Pet: ':type,
        'Name':pName,
        'Owner':owner,
    }

    pets.append(pet)

for pet in pets:
    print(pet)