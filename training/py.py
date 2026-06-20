# a = 5
# print(a)
# t = type(a)
# print(t)

# hi = "Hello, World!"
# print(type(hi))

# list = [1, 2, 3, 4, 5]
# print(type(list))

# dict = {"name": "Heyyo", "age": 30}
# print(type(dict))

# x = 1j
# print(type(x))

# d = range(5)
# print(type(d))

# q = frozenset([1, 2, 3])
# print(type(q))

# e = memoryview(bytes(5))
# print(type(e))

# p = None
# print(type(p))

# float = 3.14
# print(type(float))

# set = {"apple", "banana", "cherry"}
# print(type(set))

# bytearray = bytearray(5)
# print(type(bytearray))

# tuple = (1, 2, 3)
# print(type(tuple))


# userInput = int(input("Enter anything: "))
# print(type(userInput))

# val1 = int(input("Enter first value: "))
# val2 = int(input("Enter second value: "))
# print("Sum of the two values is:", val1 + val2)

while True:
    marks = int(input("Enter your grades: "))
    
    if marks > 100 or marks < 0:
        print("Enter a valid Input")
        continue
    elif marks <= 39:
        print("Failed")
        break 
    elif marks >= 40 and marks <= 60:
        print("Average")
        break
    elif marks >= 60 and marks <= 80:
        print("Good")
        break
    else:
        print("Outstanding")
        break