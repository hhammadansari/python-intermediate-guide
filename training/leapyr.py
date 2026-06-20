# print("Enter a any year to know if it will be a leap year or not")
# year = int(input("Year: "))

# if (year % 100) != 0 and (year % 4 == 0) or (year % 400) != 0:
#     print("It is a Leap Year")
# else:
#     print("Its not a leap year")

print("Enter any year to know if it will be a leap year or not")
year = int(input("Year: "))

if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
    print("It is a Leap Year")
else:
    print("It is not a Leap Year")