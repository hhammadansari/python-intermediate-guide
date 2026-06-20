frens=['Moi','Darlein','Elliot','Obama','Gigga nigga']
favLangs={
    'Moi':'bash',
    'Elliot':'kali',
    'Obama':'html',
}
for name, lang in favLangs.items():
    print(f'{name}! I see you fw {lang.title()}')

for name in frens:
    if name not in favLangs.keys():
        print(f'Take the poll {name}!')