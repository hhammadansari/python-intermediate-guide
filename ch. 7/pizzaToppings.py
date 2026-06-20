promt='What toppings would you like to add'
promt+='\nType "Done" when done: '
while True:
    toppings=input(promt).title()
    if toppings=='Done':
        print('Preparing your pizza!')
        break
    else:
        print(f'Adding {toppings}...')