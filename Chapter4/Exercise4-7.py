import re

def is_valid(password):
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[$#@]", password):
        return False
    if len(password) < 6 or len(password) > 16:
        return False
    return True

while True:
    password = input("Give a valid password: ")
    if is_valid(password):
        print("Valid password")
        break
    print("NOT a valid password")
    
