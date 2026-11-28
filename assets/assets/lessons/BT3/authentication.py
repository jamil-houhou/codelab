import hashlib
import hmac
import os
import secrets

users = {}

def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt, digest

def register(username, password):
    users[username] = hash_password(password)   # never store the plain password

def login(username, password):
    if username not in users:
        return None
    salt, saved = users[username]
    _, attempt = hash_password(password, salt)
    if hmac.compare_digest(saved, attempt):
        return secrets.token_hex(16)             # session token
    return None

register("ali", "S3cret!")
print("Wrong password ->", login("ali", "secret"))
print("Right password ->", login("ali", "S3cret!"))
