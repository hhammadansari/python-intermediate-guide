def city_country(country, city):
    '''Neaty formatted Country and City'''
    map = f'{city.title()}, {country.title()}'
    return map

saudi = city_country('saudi arabia', 'jeddah')
print(saudi)

def make_album(artistName, albumTitle, numOfSongs=None):
    '''Making dictioneries of albums'''
    if numOfSongs:
        album = {'Artist Name': artistName.title(), 'Album Title': albumTitle.title(), 'No. of Songs': numOfSongs, }
    else:
        album = {'Artist Name': artistName.title(), 'Album Title': albumTitle.title(),}
    
    return album

abel = make_album('The Weeknd', 'building lights')
print(abel)

drake = make_album('drake', 'gigga nigga', 69)
print(drake)

def make_albumYoself(artistName, albumTitle, numOfSongs=None):
    '''Making dictioneries of albums by taking user inputs'''
    if numOfSongs:
        album = {'Artist Name': artistName.title(), 'Album Title': albumTitle.title(), 'No. of Songs': numOfSongs, }
    else:
        album = {'Artist Name': artistName.title(), 'Album Title': albumTitle.title(),}
    
    return album

while True:
    print('\nType "Done" to exit')
    artistName = input('Enter the name of the artist: ')
    if artistName.title() == 'Done':
        break
    albumTitle = input('Enter the title of the album: ')
    q=input('Do you want to include number of songs? (Yes/No): ')
    if q.title() == 'Yes':
        numOfSongs = int(input('Enter the number of songs in the album: '))
        album = make_albumYoself(artistName, albumTitle, numOfSongs)
        print(f'\n{album}')
    else:
        album = make_albumYoself(artistName, albumTitle)
        print(f'\n{album}')