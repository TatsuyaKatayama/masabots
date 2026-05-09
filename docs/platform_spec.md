# masabots エージェントプラットフォーム仕様書 (V11 対応)

## 1. 概要
`masabots` は、LLM CLI（Claude Code, Codex, Gemini CLI, OpenCode）を「脳」とし、`masatools` を「手足」としてパッケージングした自律駆動エージェントの実行基盤である。

## 2. エージェント駆動モデル
- **脳 (LLM CLI)**: コンテナ起動時に一度だけ自然言語で「監視と処理の継続」を指示。
- **アダプター**: `masatools` を MCP サーバーとして起動し、LLM CLI に接続。
- **ループ制御**: LLM CLI が `check_board()` の結果に基づき、自律的に思考・実行のループを継続する。

## 3. Docker 構成

### 3.1 レイヤー構造
1. **Base**: Ubuntu + NATS CLI + AWS CLI。
2. **LLM CLI**: `claude-code`, `gemini-cli`, `opencode` 等のインストール。
3. **MCP Server**: `masatools` ベースの MCP サーバー。
4. **Config**: `/etc/agent/` 配下の設定ファイルとプロンプト。

### 3.2 ボリュームマウント
- `/work` にホストの高速 SSD をマウントし、巨大データを永続化（居座り運用）。

## 4. LLM CLI 設定

### 4.1 MCP 設定 (`bbs-mcp.json`)
各 CLI が `bbs-mcp` サーバーを認識するための設定。

### 4.2 プロンプト (`base_prompt.md`)
- 自律ループの継続指示。
- コンテキスト節約のガイドライン（完了済みスレッドの忘却）。
- S3 とローカル SSD の使い分けルール。

## 5. 死活管理
- `restart: unless-stopped` によるコンテナレベルの再起動。
- `--max-turns` 到達によるプロセスのクリーンな再起動。
