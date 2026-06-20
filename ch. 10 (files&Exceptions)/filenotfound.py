from pathlib import Path

files = ['cats.txt', 'hoomans.txt']

for file in files:
    try: #the try block should enclose the actual operation that might raise an exception, inside the loop!
        path = Path(f'C:/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/{file}')            
        print(f'\nList of {file[:-4].title()}:') #excludes the last 4 letters/places of that variable
        print(path.read_text())

    except FileNotFoundError:
        #print(f"*{file}* Not Found")
        pass #for failing silently