import time
time.sleep(1)
print("wait we are opening the system/...")
time.sleep(1)
print("=====================================================")
print("            PASSWORD STRENGTH CHECKER                ")
print("=====================================================")
time.sleep(1)
print("initializing system/...")
time.sleep(1)
print("checking system/...")
time.sleep(1)
print("scanning completed")
time.sleep(0.7)
name = input("Enter your name: ")
print("Welcome",name)
print("good to see you", name)
time.sleep(0.5)
print("in password strength checker, we check your password strength")

password = input("Enter your password: ")
time.sleep(0.5)
print("checking password pls wait/...")
time.sleep(1)
special_chars = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"

has_length = len(password) > 8
has_number = any(char.isdigit() for char in password)
has_alpha = any(char.isalpha() for char in password)
has_special = any(char in special_chars for char in password)
feedback = []
if not has_length:
    feedback.append("add more character 6 or more")
if not has_number:
    feedback.append("add at least one number")
if not has_alpha:
    feedback.append("add atleast one latter")
if not has_special:
    feedback.append("add atleast one special chars")

if all ([has_length, has_number, has_alpha, has_special]):
    print("your password is strong")
else:
    print("your password is weak, you need to improve it by following these tips:")
    for tip in feedback:
        print("-", tip)