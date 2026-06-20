#copy&paste
from pathlib import Path

path = Path('C:/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/guests.txt')
users = path.read_text()

paste = Path('C:/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/guest_list.txt')
paste.write_text(users)