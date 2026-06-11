# Claude Security Test Repository

このリポジトリは **Claude Security** のスキャン動作確認を目的としたテスト用コードです。

## ⚠️ 注意

このコードは**意図的に脆弱性を含んでいます**。本番環境では絶対に使用しないでください。

## 含まれる脆弱性サンプル

| ファイル | 脆弱性の種類 | 期待されるSeverity |
|---|---|---|
| `vuln_sql_injection.py` | SQLインジェクション | High |
| `vuln_command_injection.py` | OSコマンドインジェクション | High |
| `vuln_path_traversal.py` | パストラバーサル | High / Medium |
| `vuln_deserialization_crypto.py` | 安全でないデシリアライズ、弱い暗号化 | High / Medium |

## 目的

- Claude Security のスキャン精度の確認
- False Positive / False Negative の評価
- 検出結果の深度・再現手順の品質評価

## 使用方法

1. Claude Enterprise にログイン
2. `claude.ai/security` にアクセス
3. このリポジトリ (`kojinakase/ClaudeSecuritytest`) を選択
4. スキャン実行
