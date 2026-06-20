while True:
    try:
        num_1 = int(input("Enter the 1st number: "))
        num_2 = int(input("Enter the 2nd number: "))
    except ValueError:
        print("Please enter an 'Integer'!")
    else:
        print(f"Sum = ",num_1+num_2)
        break