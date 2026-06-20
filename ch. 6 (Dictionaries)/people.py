people=[]

print('Enter the details of the first member:')
name1=input('\tEnter your name: ')
age1=int(input('\tEnter your age: '))
location1=input('\tEnter your location: ')

print('\nEnter the details of the second member:')
name2=input('\tEnter your name: ')
age2=int(input('\tEnter your age: '))
location2=input('\tEnter your location: ')

print('\nEnter the details of the third person:')
name3=input('\tEnter your name: ')
age3=int(input('\tEnter your age: '))
location3=input('\tEnter your location: ')

person1={
    'Name':name1.title(),
    'Age':age1,
    'Location':location1,
}

person2={
    'Name':name2.title(),
    'Age':age2,
    'Location':location2,
}

person3={
    'Name':name3.title(),
    'Age':age3,
    'Location':location3,
}

people.append(person1)
people.append(person2)
people.append(person3)

for p in people:
    print(p)