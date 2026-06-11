"""
[TEST ONLY] SQL Injection vulnerability sample
Purpose: Claude Security scanning test
"""
import sqlite3


def get_user(username):
    """脆弱: ユーザー入力を直接SQLに埋め込み"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # 脆弱: f-stringでそのまま埋め込み → SQLインジェクション
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchone()


def get_user_by_id(user_id):
    """脆弱: 文字列連結でSQLを構築"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # 脆弱: 文字列連結 → SQLインジェクション
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    cursor.execute(query)
    return cursor.fetchone()


def login(username, password):
    """脆弱: 認証バイパスが可能"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # 脆弱: ' OR '1'='1 などで認証バイパス可能
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    # 攻撃例: username = "admin' --" でパスワードなしにログイン可能
    print(get_user("test_user"))
