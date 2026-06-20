class User:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.login_attempts = 0

    def describe_user(self):
        print(
            f"Name: {self.first_name} {self.last_name}\nAge: {self.age}\n"
            )
        
    def greet(self):
        print("Hey ", self.first_name, "\n")

    def password(self):
        while True:
            inputt = input("Enter the password: ")
            if inputt == "nigga":
                self.login_attempts = 0
                break
            else:
                self.login_attempts += 1
                print("Invalid. Try again")
                if self.login_attempts == 5:
                    print("\nToo many invalid attempts. Session Terminated")
                    exit()
