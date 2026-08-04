from app.utils import password_hash
import secrets

def create_recovery_codes():
    """ Generates and hashes account recovery codes """
    codes = [secrets.token_urlsafe(16) for _ in range(10)]
    return codes

def hashed_codes(codes):
    hashed_codes = [
            password_hash.hash_password(code)
            for code in codes
        ]
    string_convert = ''.join(str(x) for x in hashed_codes)
    return string_convert
