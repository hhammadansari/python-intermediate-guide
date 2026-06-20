shortMsgs=[
    'Control is an illusion',
    'Your mind is capable of things beyond comprehension',
    'Lust is the biggest rock in the road',
    'What is it that you want?',
    'It wont go away',
]
sentMsgs=[]

def sendingMsgs(msgs, sent):
    '''Sending Messages'''
    while msgs:
        msg = msgs.pop()
        print(f'\n{msg}')
        sent.append(msg)

sendingMsgs(shortMsgs[:], sentMsgs) # using '[:]' sends a copy of the list instead of the original. This way the original list remains unchanged

print(f'\n{shortMsgs}')
print(sentMsgs)