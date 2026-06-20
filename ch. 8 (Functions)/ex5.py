def makeShawarma(*stuffings): # using asterisk in the parameter name lets us take as many inputs(parameters) as possible. Its useful when you dont know ahead of time how many argumnets a function needs to accept.
    # it tells python to make a tuple called toppings containing all the values this function receives even if it is one.
    '''Making Shawarma'''
    print('Adding followings in your shawarma:')
    for stuffs in stuffings:
        print(f'- {stuffs.title()}')

makeShawarma('chicken', 'sause', 'veggies')

def buildProfile(first, last, **addinfo): # using double asterisk before a parameter lets us accept as many key value pairs as the calling statement provides. Basically creating a dictionary.
    '''Build user profile'''
    addinfo['first_name']=first
    addinfo['last_name']=last
    return addinfo

user_profile=buildProfile('Hammad','Ansari',
                          location='Lucknow',
                          interest='Cyber security',
                          birthplace='Jeddah')
print(f'\n{user_profile}')

def buildCar(manufacturer, model, **car):
    '''Jus Car'''
    car['manufacturer']=manufacturer
    car['model']=model
    return car

car=buildCar('Porche','911',
             interior='Red',
             expensive=True,
             color='White')
print(f'\n{car}')


# make sure to list single or double asterisk at the end.
# maybe you can use both by stating method (like xyz parameter = dhsjhb) maybe lookout how to do so!