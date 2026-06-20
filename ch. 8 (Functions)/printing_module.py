def word(quote, author, book=None):
    '''Prints a quote, author and the book it is from(optional)'''
    if book:
        print(f'\n"{quote}"\n\t- {book.title()} by {author.title()}')
    else:
        print(f'\n"{quote}"\n\t- {author.title()}')