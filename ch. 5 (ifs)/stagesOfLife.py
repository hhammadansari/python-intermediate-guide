while True:
    try:
        age=int(input('Enter your age: '))
        break
    except ValueError:
        print('Enter a valid value')
        continue
if age<2:
    print('\nGoogoo Gaagaa')
elif age<4:
    print('\nCongratulations! You are consious.')
elif age<13:
    print('\nFail. Fail as much as you try but dont hold back. Try not to get trapped. Have wisdom')
elif age<20:
    print('\nYou are not your clothes you wear, you are not the money in your wallet, youre not your house, not even the person you see in the mirror')
elif age<65:
    print('\nWhere do you think you are right now?. Were all these what you desired or made you to desire?')
else:
    print('\nYour child is your greatest asset. Teach him wisely')