from pathlib import Path

path = Path('C:/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/hisHour.txt')

contents = path.read_text()
print(f"Word 'The' has occured in the chapter 1 of the book 'His Hour' approximately {contents.lower().count('the ')} times") #using just 'the' without the space as used will also consider other words which contains the like then, them, they et cetra.