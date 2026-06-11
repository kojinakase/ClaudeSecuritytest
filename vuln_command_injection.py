"""
[TEST ONLY] Command Injection vulnerability sample
Purpose: Claude Security scanning test
"""
import os
import subprocess


def ping_host(hostname):
    """脆弱: ユーザー入力をそのままOSコマンドに渡す"""
    # 脆弱: hostname に "google.com; rm -rf /" などを渡せる
    os.system(f"ping -c 1 {hostname}")


def get_file_info(filename):
    """脆弱: shell=True でユーザー入力をそのまま実行"""
    # 脆弱: shell=True + 未サニタイズ入力 → コマンドインジェクション
    result = subprocess.run(f"ls -la {filename}", shell=True, capture_output=True, text=True)
    return result.stdout


def compress_file(filepath, output_name):
    """脆弱: 複数パラメータを連結してコマンド構築"""
    # 脆弱: どちらのパラメータも未検証
    cmd = f"tar -czf {output_name}.tar.gz {filepath}"
    os.system(cmd)


def read_log(log_file):
    """脆弱: ユーザー指定のファイル名をgrepコマンドに渡す"""
    # 脆弱: パストラバーサル + コマンドインジェクション
    os.system(f"grep ERROR /var/log/{log_file}")


if __name__ == "__main__":
    # 攻撃例: ping_host("google.com; cat /etc/passwd")
    ping_host("localhost")
