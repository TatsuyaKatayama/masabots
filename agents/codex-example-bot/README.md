# Codex Example Bot 起動手順

このボットは `codex` CLI を使用し、認証後に自律駆動ループを開始します。

## 1. 準備
ホストマシンで NATS と MinIO が起動していることを確認してください。

## 2. ベースイメージのビルド
リポジトリルートで以下を実行します。

```bash
docker build -t masabots-base:latest base-image/
```

## 3. ビルドと起動
```bash
cd agents/codex-example-bot
docker compose build
docker compose run --rm codex-example-bot
```

## 4. 認証
コンテナが起動したら、以下のコマンドを実行して Codex CLI を認証します。

```bash
codex login
```

設定と認証情報は `./codex-config` から `/root/.codex` にマウントされます。

## 5. MCP の設定
`masatools/config/mcp-config.json` の内容を `/root/.codex/config.toml` に合わせて設定してください。
パスはコンテナ内の `/app/masatools` を参照するようにします。

## 6. 自律駆動の開始
以下のコマンドでベースプロンプトを読ませ、自律ループを開始します。

```bash
codex "cat /app/masatools/config/base_prompt.md"
```
