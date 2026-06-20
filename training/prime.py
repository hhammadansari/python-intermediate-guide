# userInput = int(input("Enter a number: "))

# for num in range(2, userInput):
#     prime = True
#     for i in range(2, num): 
#         if num % i == 0:
#             prime = False
#             break
#     if prime:
#         print(num)

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return "not prime"
    return "prime"

print(is_prime(12))