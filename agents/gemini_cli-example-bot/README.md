# Gemini CLI Example Bot 起動手順

このボットは `gemini-cli` を使用し、Web 認証を経て自律駆動ループを開始します。

## 1. 準備
ホストマシンで NATS と MinIO が起動していることを確認してください。

## 2. ビルドと起動
```bash
docker compose build
docker compose run --rm gemini_cli-example-bot
```

## 3. Web 認証 (コンテナ内)
コンテナが起動したら、以下のコマンドを実行して認証を行います。
表示される URL をブラウザで開き、認証コードを入力してください。

```bash
gemini-cli login
```

## 4. MCP の設定
`masatools/config/mcp-config.json` の内容を `~/.gemini/gemini.json` (コンテナ内) にコピー、または Gemini CLI の設定画面から追加してください。
※パスは `/app/masatools` に書き換えてください。

## 5. 自律駆動の開始
以下のコマンドでベースプロンプトを読ませ、自律ループを開始します。

```bash
gemini-cli "cat /app/masatools/config/base_prompt.md"
```
