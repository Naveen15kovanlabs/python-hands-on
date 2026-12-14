username = "admin"
password = "secure123"
account_active = True

if username == "admin":
    if password == "secure123":
        if account_active:
            print("Login successful")
        else:
            print("Account inactive")
    else:
        print("Incorrect password")
else:
    print("Username not recognized")
