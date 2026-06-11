"""
[TEST ONLY] Path Traversal vulnerability sample
Purpose: Claude Security scanning test
"""
import os


BASE_DIR = "/var/www/uploads"


def read_file(filename):
    """脆弱: ユーザー指定のパスをそのまま開く"""
    # 脆弱: filename = "../../etc/passwd" でシステムファイルを読める
    filepath = os.path.join(BASE_DIR, filename)
    with open(filepath, "r") as f:
        return f.read()


def download_report(report_name):
    """脆弱: ディレクトリトラバーサルチェックなし"""
    # 脆弱: ../../../etc/shadow なども読み取れる
    path = BASE_DIR + "/" + report_name
    with open(path, "rb") as f:
        return f.read()


def delete_temp_file(filename):
    """脆弱: 任意ファイルを削除される可能性"""
    # 脆弱: パス正規化なしに削除
    filepath = os.path.join("/tmp/workdir", filename)
    os.remove(filepath)


def save_upload(filename, content):
    """脆弱: アップロード先パスの検証なし"""
    # 脆弱: filename に "../app/config.py" などを指定して上書き可能
    filepath = os.path.join(BASE_DIR, filename)
    with open(filepath, "w") as f:
        f.write(content)


if __name__ == "__main__":
    # 攻撃例: read_file("../../etc/passwd")
    print("Path traversal test")
