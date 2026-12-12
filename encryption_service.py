import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet

load_dotenv()

env_key = os.getenv("ENCRYPTION_KEY")

if not env_key:
    raise RuntimeError(
        "ENCRYPTION_KEY environment variable is missing"
    )

try:
    _fernet = Fernet(env_key.encode())
except Exception as e:
    raise RuntimeError("Invalid ENCRYPTION_KEY") from e


def encrypt_file(file_bytes):
    return _fernet.encrypt(file_bytes)


def decrypt_file(encrypted_bytes):
    return _fernet.decrypt(encrypted_bytes)
