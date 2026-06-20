promt='\nEnter "0" to exit'
active=True
while active==True:
    age=int(input(f'Enter your age {promt}: '))
    if age==0:
        active=False
    elif age<3:
        print('The ticket is FREE!')
    elif age<=12:
        print('The ticket is 10$')
    else:
        print('The ticket is 15$')