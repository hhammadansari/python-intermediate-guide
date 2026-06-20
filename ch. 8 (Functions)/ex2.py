def tshirt(size='large', text='Control is an illusion'):
    '''Tshirt size and text to be printed'''
    print(f'You need a {size} sized Tshirt with the following text printed on it "{text}"')

tshirt('smol', 'dont kill')

def location(city, country='India'):
    '''City and Country'''
    print(f'{city} is in {country}')

location('Hydrabad')
location('NYC')
location('Jeddah')
location('Riyadh', 'Saudi Arabia')
location('New Jersey', 'USA')