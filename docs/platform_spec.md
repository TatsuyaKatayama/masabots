# masabots エージェント基盤仕様書

## 1. 概要
`masabots` は、`masatools` SDK を利用して構築される自律型エージェントの実行プラットフォームである。Docker によるパッケージング、LLM アダプター、プロンプト管理、および自律ループ制御を担当する。

## 2. システム構成

### 2.1 Docker パッケージング
- **ベースイメージ**: Ubuntu/Debian をベースに、Python, `masatools`, NATS CLI, AWS CLI をインストール。
- **マウント設定**: ホストの SSD を `docker run -v /host/data:/work` で接続。`/work/{agent_id}/{thread_id}/` 階層でデータを永続化。

### 2.2 自律ループ制御 (Orchestrator)
1. **Wait**: `check_board()` を周期的に実行。
2. **Fetch**: タスク発見後、`sync_from_s3()` で入力データを `/work` へロード。ステータスを `PROCESSING` に更新。
3. **Compute**: LLM がツールを呼び出し、計算または解析を実行。
4. **Export**: 結果を軽量化し、`sync_to_s3()` で S3 へ転送。
5. **Publish**: `post_response()` で `SUCCESS` または `ERROR` を報告。
6. **Remain**: ローカルデータを削除せずに待機。

### 2.3 LLM アダプター
- **Gemini**: Agent Skills 形式で `masatools` の関数を公開。
- **Claude**: MCP (Model Context Protocol) サーバーとして `masatools` をラップ。

## 3. プロンプト管理
- **Base Prompt**: エージェントの基本行動規範 (S3 利用ルール、居座り運用等)。
- **Expert Prompt**: 専門役割の定義 (振動解析、数値計算、RAG 等)。
- **Task Prompt**: 個別タスクから抽出された具体的な指示。

## 4. 専門スキル (skills/specialized/)
- 各エージェント固有のロジック (OpenFOAM 実行、データスキャン等) をツールとして実装。
