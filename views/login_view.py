def login_account():
    while True:
        email = input("Enter your email: ").lower()
        password = input("Enter your password: ")
        especiales = [
    "!", "@", "#", "$", "%", "^", "&", "*",
    "(", ")", "-", "_", "=", "+",
    "[", "]", "{", "}",
    ";", ":", ",", ".", "?",
    "/", "\\", "|"
]
        if (email.endswith("@gmail.com") or email.endswith("@yahoo.com")) and (email.split("@")[0]):
            return True
        if (" " not in password) and (len(password) > 8) and (password.isupper()) and (password in especiales):
            return True
        print("Invalid email or password. Please try again.")