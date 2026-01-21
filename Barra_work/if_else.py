email = "ahrcee@gmail.com"
password = "Password123"
#password = password.upper()
valid = True
password = password.strip()


if password == (""):
    print("Password not valid")
    valid = False

if not(len(password) >= 8):
    print("Password not valid")
    valid = False

if not(any(char.isupper() for char in password)):
    print("Password is not valid")
    valid = False

if not(any(char.islower() for char in password)):
    print("Password is not valid")
    valid = False

if password == email:
    print("Password is not valid")
    valid = False

if (" ") in password:
    print("Password is not valid")
    valid = False

if not(password[0].isalnum() and password[-1].isalnum()):
    print("Password is not valid")
    valid = False

if valid:
    print("Password is valid")