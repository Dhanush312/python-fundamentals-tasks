# password validator 
# A password is considered strong if it meets the following criteria:
# - At least 8 characters long
# - Contains at least one uppercase letter
# - Contains at least one lowercase letter
# - Contains at least one digit
# - Contains at least one special character (e.g., !@#$%^&*()-_=+)


password = input("Enter your password: ")

length = len(password) >= 8
uppercase = any(char.isupper() for char in password)
lowercase = any(char.islower() for char in password)
digit = any(char.isdigit() for char in password)
special_char = any(char in "!@#$%^&*()-_=+" for char in password)

if length and uppercase and lowercase and digit and special_char:
    print("Password is strong.")
else:
    print("Password is weak.")