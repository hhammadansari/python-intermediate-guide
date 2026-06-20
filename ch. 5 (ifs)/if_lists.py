oneofone=[]
while True:
    list=input('Who are these 1% ? (Type DONE when you are done.) :')
    if list.lower()=='done':
        oneofoneT=[name.title() for name in oneofone]
        print(oneofoneT)
        break
    else:
        oneofone.append(list)

if 'Rothschild' in oneofoneT:
    print('Rothschild huh? They are not one of one but one')
if 'Bill Gates' in oneofoneT or 'Steve Jobs' in oneofoneT:
    print('\nBilly and Steve are one of the people who did unreverseable damage to the society. You are trapped mentally. Escape.')
while True:
    if 'Illuminati' not in oneofoneT:
        one=input('\nYou are missing someone arent you? They are everwhere and everyone knows it yet we live in a denial besause there is nothing we can do about it. You are trapped. Better accept it: ')
        if one.lower()=='illuminati':
            oneofone.append(one)
            oneofoneT=[name.title() for name in oneofone]
            break
        else:
            print('You know who I am talking about. Say it!')            
print(oneofoneT)
print('\nSo you know. You know yet your still trapped. You know yet you cant do anything about it. What possibally can anyone do anyway. It is in our roots. You dont know what is real and what is not. Whats the truth and what is made up. No one can.')
print('\nEscape. Strive for knowledge.')