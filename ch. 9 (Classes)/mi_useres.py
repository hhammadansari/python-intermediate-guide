import users
import admin as n

user1 = n.Admin("Hammad", "Ansari", 24)
user1.password()
user1.describe_user()
user1.greet()
user1.privilage.showPrivilages()

user2 = users.User("Walter", "GG", 14)
user2.describe_user()
user2.greet()

user3 = users.User("Samiya", "Ji", 14)
user3.describe_user()