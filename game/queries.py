# game/queries.py
import pymysql
from .db import game_cursor
from .hashing import game_password_hash 

class GameAccountExists(Exception):
    pass

def insert_new_game_account(login: str, raw_password: str, email: str | None = None, algo: str = "sha256"):
    hashed = game_password_hash(raw_password, algo=algo)

    try:
        with game_cursor() as cur:
            cur.execute(
                """
                INSERT INTO accounts (login, password, email)
                VALUES (%s, %s, %s)
                """,
                (login, hashed, email),
            )
    except pymysql.err.IntegrityError as e:
        # MySQL duplicate key: 1062
        if getattr(e, "args", None) and e.args[0] == 1062:
            raise GameAccountExists(f"Login '{login}' already exists in game DB.") from e
        raise