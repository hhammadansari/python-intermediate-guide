from pathlib import Path

path = Path('/Users/hehnv/OneDrive/Desktop/python/ch. 10 (files&Exceptions)/preception.txt')
contents = path.read_text()
print(f"{contents}\n")

######
content = []

linesLen = 50 #we want only 50 char in each line
i = 0

while i < len(contents):
    lines = contents[i:i+linesLen]
    content.append(lines) #each of the 50 lines is stored in the content list one by one
    i += linesLen

for line in content:
    print(line)

print("\n")
#######

for lines in contents.splitlines():
    print(lines)

print("\n")
#######

# contents.replace('fuzzy', 'glitchy')
# print(contents)  

##this wont work because the strings are immutable in python. Since I haven't assigned the result back to a variable, the new string is discarded. The original string remains unchanged unless explicitly reassigned.

##we can directly print:
# print(contents.replace('fuzzy', 'glitchy')) ##the original one remains unchanged this way

##or the most preferrable - we can create a variable and assign the modified one in that:
modified = contents.replace('fuzzy', 'glitchy')
print(modified)