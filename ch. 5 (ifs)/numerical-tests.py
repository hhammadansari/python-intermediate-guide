while True:
    try:
        num=int(input('Enter a number between 1 to 10: '))
        if num>=1 and num<=4:
            print('They are unconsious. Alive and Dead at the same time. Changing')
            break
        elif num==5 or num==10:
            print('Seems alike isnt it?. But it isnt it')
            break
        elif num>5 and num<10:
            print('You do not have much time son of man')
            break
        else:
            print('Choose between 1 to 6 only')
            continue
    except ValueError:
        print('Invalid Input')
        continue