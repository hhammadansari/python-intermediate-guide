# Key value pairs in key value pairs
cities={
    'New York City':{
        'Located':'USA',
        'Fact':'Honking your horn is illegal'
    },

    'Mumbai':{
       'Located':'India',
       'Fact':"Asia's largest slum is located in mumbai",
    },

    'Dubai':{
        'Located':'United Arab Emirates',
        'Fact':'The police force in Dubai spends more on each of their super cars than it costs to send a child to college in USA'
    },

    'Istanbul':{
        'Located':'Turkey',
        'Fact':'Was the capital of many empires'
    }
}

for city, info in cities.items():
    print(f'\nCity: {city}')
    for i,n in info.items():
        print(f'\t{i}: {n}')