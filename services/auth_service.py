import hashlib, hmac
from core.config import APP_SECRET

def hash_password(password: str) -> str:
    salt = APP_SECRET.encode()
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 180_000).hex()

def verify_password(password: str, hashed: str) -> bool:
    return hmac.compare_digest(hash_password(password), hashed)
