alienColour=['red', 'green', 'yellow']
while True:
    alien=input('Enter the colour of your alien: ')
    if alien.lower() in alienColour:
        if alien.lower()=='green':
            print('+5 points')
        elif alien.lower()=='yellow':
            print('+10 points')
        else:
            print('+15 points')
        break
    else:
        print('Enter a valid colour')