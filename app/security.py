from datetime import datetime, timedelta, timezone
from jose import jwt
from passlib.context import CryptContext
from .config import settings
pwd = CryptContext(schemes=['argon2'], deprecated='auto')
def hash_password(value: str) -> str: return pwd.hash(value)
def verify_password(value: str, hashed: str) -> bool: return pwd.verify(value, hashed)
def make_token(employee_id: str, role: str) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({'sub': employee_id, 'role': role, 'iat': now, 'exp': now + timedelta(minutes=settings.jwt_expire_minutes)}, settings.jwt_secret, algorithm='HS256')
def decode_token(token: str): return jwt.decode(token, settings.jwt_secret, algorithms=['HS256'])
