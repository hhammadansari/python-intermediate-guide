sandwich_orders=['Chicken','Pastrami','Sawarma','Pastrami','Falafel','Kebab','Pastrami',]
finishedOrders=[]

print('Deli has ran out of Pastrami\n')
while 'Pastrami' in sandwich_orders:
    sandwich_orders.remove('Pastrami')

while sandwich_orders: # Do not add 'while True' here case it will throw error once the list is empty.
    order=sandwich_orders.pop()
    print(f'{order} sandwich ready!')
    finishedOrders.append(order)

print('\nFollowing sandwiches are ready:\n')
for orders in finishedOrders:
    print(f'\t{orders}')