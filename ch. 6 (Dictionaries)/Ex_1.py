friend={'name':'hammad', 'place':'lucknow', 'age':20}
print(friend)

#favourite numbers
error={
    401:'Unauthorized',
    402:'Payment Required',
    403:'Forbidden',
    404:'Not Found',
    405:'Method Not Allowed',
    406:'Not Acceptable',
    407:'Proxy Authentication Required',
    408:'Request Timeout',
    409:'Conflict',
    410:'Gone',
}
print('Enter the error you want to find about')
errors=[401,402,403,404,405,406,407,408,409,410]
while True:
    find=int(input('error: '))
    if find in errors:
        found=error[find]
        print(found)
        break
    else:
        print('Invalid. Try again')