# userInput = int(input("Enter a number: "))
# i = str(userInput)

# if i == i[::-1]:
#     print(i, "is a palindrome")
# else:
#     print(i, "is not a palindrome")

def is_palindrome(a):
    if a == a[::-1]:
        return f"The word {a} is a palindrome"
    else:
        return f"The word {a} is not a palindrome"

input = input("Enter a word: ")
is_palindrome(input)