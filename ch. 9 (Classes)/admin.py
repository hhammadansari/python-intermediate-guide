from users import User
class Privilages:
    def __init__(self):
        self.privilages = ["Can add post", "Delete post", "Ban a user", "Say the n word\n"]
        
    def showPrivilages(self):
        print("You have the following privilages: \n")
        for privilage in self.privilages:
            print(privilage)



class Admin(User):
    def __init__(self, first_name, last_name, age):
        super().__init__(first_name, last_name, age)
        self.privilage = Privilages()