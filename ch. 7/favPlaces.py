frens=['Shams','Elliot','Yashim','Darlein','Moi']
poll={}
promt=('If you could visit one place on the earth, where would you visit ')
for fren in frens:
    place=input(f'{promt}{fren}? ').title()
    poll[fren]=place
print('\n')
for name, place in poll.items():
    print(f'{name} likes to visit {place}')