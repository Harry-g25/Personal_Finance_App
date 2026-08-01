""" This file handles password hashing """
from argon2 import PasswordHasher


def hashed_password(password):
    """ Hashes passwords with argon2 """
    ph = PasswordHasher()
    res = ph.hash(password)
    return res

res2 = hashed_password("Tuesday14!")

def check_password(res, password): 
    """ Checks a hashed password is correct or incorrect """
    ph = PasswordHasher()
    try: 
        ph.verify(res,password)
        print("Password Correct!")
    except Exception:
        print("Incorrect Password!")


check_password(res2, "Tuesday14!")