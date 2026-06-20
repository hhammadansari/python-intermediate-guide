favFruit=['apple','bananas','mangos','her melons']
while True:
    fruit=input('What is your favourite fruit?: ')
    if fruit.lower() in favFruit:
        print(f'{fruit.title()} are indeed delicious')
        break
    else:
        print('Naww')