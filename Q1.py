username=input("Enter your username: ")

if len(username) < 5:
    print("Invalid!\nUsername must be at least 5 characters long.")
elif all(i==" " for i in username):
    print("Invalid!\nUsername cannot contain only spaces.")
elif username.lower() == "admin" or username.upper() == "ADMIN":
    print("Invalid!\nUsername cannot be 'admin'.")
else:
    print("Valid username.")