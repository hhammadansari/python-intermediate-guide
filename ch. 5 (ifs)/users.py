currentUsers=['Elliot','MrRobot','Durden','Ella','Shams','Yasheem']
currentUsersL=[]
for currentUser in currentUsers:
    currentUsersL.append(currentUser.lower())
newUsers=[]
while True:
    additional=input('Enter your username: ')
    if additional.lower() in currentUsersL:
        print('Username already taken. Choose a different username')
        continue
    else:
        newUsers.append(additional.title())
        break
print(f'Current Users: {currentUsers}')
print(f'New User: {newUsers}')