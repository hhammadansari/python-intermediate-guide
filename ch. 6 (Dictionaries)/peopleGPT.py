# Following is the simplified code given by the gpt:
people = []

for i in range(1, 4):
    print(f'\nEnter the details of member {i}:')
    name = input('\tEnter your name: ').title()
    age = int(input('\tEnter your age: '))
    location = input('\tEnter your location: ')
    
    person = {
        'Name': name,
        'Age': age,
        'Location': location,
    }
    
    people.append(person)

for p in people:
    print(p)