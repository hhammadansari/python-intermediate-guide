from datetime import datetime
from pathlib import Path
import json

date_time = datetime.now()
time = date_time.strftime(f"%d-%m-%Y %I:%M %p")

path = Path('C:/Users/hehnv/OneDrive/Desktop/dev/python/ch. 10 (files&Exceptions)/userDictionary.json')

if path.read_text().strip():
    users = json.loads(path.read_text())
else:
    users = {}  

name = input("Hey User! Enter your name: ").upper()
if name in users:
    print(f'\n{name}')
    print(f"Age: {users[name]['Age']}") #users[name]: Accesses the nested dictionary corresponding to the key name
    print('\n"'+users[name]['Advice']+'"') #accesses the value associated with the '~' key.
    print(f"-{users[name]['Time']}")
else:
    age  = int(input("Enter your age: "))
    advice = input("Anything you would like to share: ").title()

    users[name] = {
        'Age':age,
        'Advice':advice,
        'Time':time
        }
    
    path.write_text(json.dumps(users))
    print(f'\nThis will be remembered {name}')