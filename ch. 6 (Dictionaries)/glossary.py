print('Python Dictionary\n')
pyTerms={
    'List':'Used to store a list of similar data',
    'Tuple':'Basically Lists with absolute values(which cannot be changed)',
    'Conditional Statements':'If then do "this" Else do "this"',
    'Variable':'Something we assign value to',
    'Syntax':'Rule',
}
for terms in pyTerms:
    print(f'{terms}:','\n\t',pyTerms[terms],'\n')

pyTerms2={
    'Dictionary':'Where you can store key value pairs of a kind',
    'Comments':'Not a part of code',
    'Loops':'Do "this" until typa shi',
    'Int':'Numbers witout decimals',
    'Boolean':'True or False',
}

pyTerms_updated= pyTerms | pyTerms2 # basically merges the lists in this situation

# Here's what happens step-by-step:

# - Merging Dictionaries: When you use pyTerms | pyTerms2, it creates a new dictionary by combining the contents of both pyTerms and pyTerms2.
# - Conflict Handling: If both dictionaries have the same key, the key-value pair from the second dictionary (pyTerms2) will overwrite the one from the first dictionary (pyTerms) in the resulting dictionary.

print('\nUpdated list\n')
for terms in pyTerms_updated:
    print(f'\n{terms}:','\n\t',pyTerms_updated[terms],'\n')

print('\nRivers\n')
rivers={
    'nile':'egypt',
    'ganga':'india',
    'amazon':'brazil',
    'Yangtze':'china',
    'volga':'russia',
    'thames':'england',
}
for river, country in rivers.items(): #for accessing keys and values simultaneously
    print(f'{river.title()} runs through {country.title()}.')

print('\nName of Rivers:\n')
for r in rivers:
    print(r.title())

print('\nName of Countries:\n')
for c in rivers.values():
    print(c.title())