# Write a Python program to create a User class that stores a username and a password. Add a check_password(input_password) method that returns True if the input matches the stored password, and False otherwise.

class User:
    def __init__(self,username,password):
        self.name=username
        self.password=password
    def check_password(self,input_password):
        return  self.password==input_password
u1 = User("alice", "secure123")
print(u1.check_password("secure123"))
print(u1.check_password("wrongpass"))
            

    