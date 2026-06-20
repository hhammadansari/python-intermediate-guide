hammad=['Singapore','Pondicherry','Swizerland']
sara=['Saudi Arabia','Japan','Dubai','China']
ayesha=['Delhi','KSA',]
moi=['New York','Mumbai',]

favPlaces={
    'Hammad':hammad,
    'Sara':sara,
    'Ayesha':ayesha,
    'Me':moi
}

for names, places in favPlaces.items():
    print(f'{names} wish to visit {places}!')