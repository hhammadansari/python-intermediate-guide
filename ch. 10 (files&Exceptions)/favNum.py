from pathlib import Path
import json

path = Path('C:/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/favNum.json')
file = path.read_text()

if file:
    print(f"Your favourite number is {json.loads(file)}") #.loads retrives data
else:
    fav_num = int(input("Enter your favourite number: "))
    path.write_text(json.dumps(fav_num)) #.dumps stores data
    print("Your favourite number will be remembered stranger")
