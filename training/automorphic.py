def automorphic(n):
    num = n*n
    if num % (10**len(str(n))) == n:
        return f"{n} is an Automorphic number"
    else:
        return f"{n} is Not an Automorphic number"

userInput = int(input("Enter a number: "))
automorphic(userInput)