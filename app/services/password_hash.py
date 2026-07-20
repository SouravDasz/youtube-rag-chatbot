from passlib.context import CryptContext

pwd_context=CryptContext(
    schemes=["pbkdf2_sha256", "bcrypt"],
    deprecated="auto"
)

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(password:str,hash_password:str):
    return pwd_context.verify(password,hash_password)