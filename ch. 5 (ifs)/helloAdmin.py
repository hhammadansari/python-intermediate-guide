print('Group 1:')
usernames=['Hummad','Hammad','Hamoody','Hamad','Mohammad']
for names in usernames:
    if names=='Hammad':
        print(f'\nHello {names.title()}, Nice to see you, me')
    else:
        print(f'\nHey {names.title()}, thank you for seeing.')
print('\nGroup 2:')
users=[]
if users:
    for user in users:
        print(f'\nWelcome {user.title()}')
else:
    print('We need to find some users!')