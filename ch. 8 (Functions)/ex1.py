def message():
    '''Displays what we will study in this chapter'''
    print('Hello friend. Hello frien---\nHey friend, In this chapter we will be learning about functions which are basically sort of variables in this case you can store your defined function.')

message()

def book(title):
    '''Favourite Book'''
    print(f'\nOne of my best read is {title.title()}. Truly fasinating.')

book('the Fourty Rules of Love')

def make_shirt(size,text):
    '''Shirt size and the text to be printed'''
    print(f'\nShirt size: {size} \nText to be printed: {text}')

print('\nFor the T-shirt')
size=int(input('Enter shirt size: '))
text=input('Input the text you would like to print on your shirt: ')

make_shirt(size,text)