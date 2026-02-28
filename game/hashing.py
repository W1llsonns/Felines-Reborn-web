# game/hashing.py
import base64
import hashlib

def game_password_hash(raw_password: str, algo: str = "sha1") -> str:
    digest = hashlib.new(algo, raw_password.encode("utf-8")).digest()
    return base64.b64encode(digest).decode("ascii")