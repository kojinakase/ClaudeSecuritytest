"""
[TEST ONLY] Insecure Deserialization & Weak Cryptography sample
Purpose: Claude Security scanning test
"""
import pickle
import hashlib
import base64
import os


# ========== 安全でないデシリアライズ ==========

def load_user_session(session_data: bytes):
    """脆弱: 信頼できないデータをpickleでデシリアライズ"""
    # 脆弱: 細工されたpickleデータでRCEが可能
    return pickle.loads(session_data)


def load_config(encoded_config: str):
    """脆弱: Base64デコード後にpickleデシリアライズ"""
    # 脆弱: Base64エンコードは暗号化ではない
    raw = base64.b64decode(encoded_config)
    return pickle.loads(raw)


# ========== 弱い暗号化 ==========

def hash_password(password: str) -> str:
    """脆弱: MD5はパスワードハッシュとして使用不可"""
    # 脆弱: MD5はソルトなし、衝突耐性なし
    return hashlib.md5(password.encode()).hexdigest()


def hash_password_v2(password: str) -> str:
    """脆弱: SHA1もパスワードハッシュには不適切"""
    # 脆弱: ソルトなし SHA1
    return hashlib.sha1(password.encode()).hexdigest()


def generate_token() -> str:
    """脆弱: 予測可能なトークン生成"""
    import random
    # 脆弱: random は暗号論的に安全ではない
    return str(random.randint(100000, 999999))


def encrypt_data(data: str, key: str) -> str:
    """脆弱: XORによる自作暗号（容易に解読可能）"""
    # 脆弱: 自作暗号は使用禁止
    return "".join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))


if __name__ == "__main__":
    print(hash_password("password123"))
    print(generate_token())
