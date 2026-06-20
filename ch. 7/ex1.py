car=input('Which Car do you like to rent? ')
print(f'Let me check if we have {car.title()} and get to in 2 to 3 business days')

cafe=input('\nHow many members do you want to reserve the table for? ')
cafe=int(cafe)
if cafe<=8:
    print('Your table is reserved for the night')
else:
    print('Sorry. Unavailable.')

num=int(input('\nEnter a number: '))
if num % 10 == 0:
    print('Its a multiple of 10')
else:
    print('Its not a multiple of 10')