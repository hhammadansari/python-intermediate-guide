poll={}
while True:
    name=input('\nEnter your name: ').title()
    place=input(f'If you could visit one place where would you visit {name}? ').title()
    
    poll[name]=place

    res=input('\nDo you want to take more response? (yes/no): ').title()
    if res=='No':
        print('---Poll Ends---')
        break
print('\n')
for name, place in poll.items():
    print(f'{name} wants to visit {place}')