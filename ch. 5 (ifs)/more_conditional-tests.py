#string equality
square='literally square'
print('Why do you think a square(power 2) is called a square?')
while True:
    try:
        ans=input('Enter your answer:')
        if ans.lower()==square:
            print('Correct')
            break
        else:
            print("Try again (the first word is 'literally')")
    except:
        continue
#string inequality
print('Guess the word that starts with n and ends with a')
while True:
    word=input("Enter the word:")
    if word.lower()=="done":
        break
    if word.lower().startswith('n') and word.lower().endswith('a'):
        if word.lower()=='nigga':
            print('You are done lil one **incoming cops at your adderess')
            break
        else:
            print('+1 social score')
            continue
    else:
        print('Invalid Input -1 social score')
        continue