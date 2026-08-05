""" This file handles password hashing """
from argon2 import PasswordHasher

def hash_password(password):
    """ Hashes passwords with argon2 """
    ph = PasswordHasher()
    res = ph.hash(password)
    return res

def check_password(hashed_password, password): 
    """ Checks a hashed password is correct or incorrect """
    ph = PasswordHasher()
    try: 
        ph.verify(hashed_password,password)
        return True
    except Exception:
        return False


if __name__ == "__main__": 
    password = "Password123"
    res = hash_password(password)
    print(res)
    check_password(res, password)