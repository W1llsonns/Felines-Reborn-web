import os
import pymysql
from contextlib import contextmanager
from dotenv import load_dotenv

load_dotenv()

@contextmanager
def game_cursor(dict_cursor: bool = True):
    """
    Read-only cursor do XAMPP MariaDB/MySQL.
    Zwraca słowniki (kolumny jako klucze) jeśli dict_cursor=True.
    """
    cursor_class = pymysql.cursors.DictCursor if dict_cursor else None

    conn = pymysql.connect(
        host=os.getenv("GAME_DB_HOST", "localhost"),
        port=int(os.getenv("GAME_DB_PORT", "3306")),
        user=os.getenv("GAME_DB_USER", "root"),
        password=os.getenv("GAME_DB_PASSWORD", ""),
        database=os.getenv("GAME_DB_NAME"),
        charset="utf8mb4",
        cursorclass=cursor_class,
        autocommit=True,
    )
    try:
        with conn.cursor() as cur:
            yield cur
    finally:
        conn.close()


def test_connection() -> list:
    with game_cursor() as cur:
        cur.execute("SHOW TABLES")
        return cur.fetchall()[:20]