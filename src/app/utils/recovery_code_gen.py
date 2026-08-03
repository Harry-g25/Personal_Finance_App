from app.utils import password_hash
import secrets

def create_recovery_codes():
    """ Generates and hashes account recovery codes """
    codes = [secrets.token_urlsafe(16) for _ in range(10)]
    hashed_codes = [
        password_hash.hash_password(code)
        for code in codes
    ]
    return codes, hashed_codes


if __name__ == "__main__": 
    create_recovery_codes()