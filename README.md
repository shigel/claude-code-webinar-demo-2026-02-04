# Claude Code Harness 検証デモ

Claude Code における「Harness（ハーネス）」の有無が実装プロセスにどのような影響を与えるかを検証したデモリポジトリです。

## 背景

Claude Code v2.1.2 では、`CLAUDE.md` と `harness/` ディレクトリを使って、AIエージェントの動作を構造化できます。本リポジトリでは、同じタスク（`/health` エンドポイントの実装）を Harness あり/なしの両方で実行し、結果を比較しました。

## ディレクトリ構成

```
.
├── AI-Driven-PM-PdM-2026-02-04-00-harness-template/  # Harnessテンプレート
├── AI-Driven-PM-PdM-2026-02-04-01/                   # Harnessなし (Python/FastAPI)
├── AI-Driven-PM-PdM-2026-02-04-02/                   # Harnessなし (Python/FastAPI)
├── AI-Driven-PM-PdM-2026-02-04-03/                   # Harnessあり (Node.js/Express)
├── AI-Driven-PM-PdM-2026-02-04-04/                   # Harnessあり (Node.js/Express)
├── harness-comparison-report.md                      # 比較レポート
└── ChatGPT.log                                       # セッションログ
```

## 検証結果サマリー

| セッション | Harness | 言語 | 実行時間 | コスト |
|------------|---------|------|----------|--------|
| 01 | なし | Python (FastAPI) | 約4分9秒 | $0.57 |
| 02 | なし | Python (FastAPI) | 約3分11秒 | $0.39 |
| 03 | あり | Node.js (Express) | 約49秒 | $0.49 |
| 04 | あり | Node.js (Express) | 約3分42秒 | $0.52 |

詳細は [harness-comparison-report.md](harness-comparison-report.md) を参照してください。

## Harnessとは

Harnessは、Claude Codeに対して一貫した作業フローを提供する仕組みです。

```
project/
├── CLAUDE.md                    # Claudeへの指示書
├── .claude/
│   ├── settings.json            # Claude Code設定
│   └── hooks/
│       └── stop_gate.sh         # 停止時フック
├── harness/
│   ├── claude-progress.txt      # 進捗ログ
│   └── feature_list.json        # 機能リスト (passes: true/false)
└── scripts/
    └── init.sh                  # サニティチェックスクリプト
```

### Harnessの効果

- **一貫性**: 実装の一貫性が向上
- **自動化**: 進捗管理・機能確認が自動化
- **コンテキスト**: セッション間で進捗情報を引き継ぎ可能
- **品質保証**: init.shによるサニティチェック

## 使い方

### テンプレートを使って新規プロジェクトを作成

```bash
cp -r AI-Driven-PM-PdM-2026-02-04-00-harness-template/ my-new-project/
cd my-new-project
# Claude Codeでタスクを実行
```

### 各セッションのコードを実行

**Harnessなし (Python/FastAPI):**
```bash
cd AI-Driven-PM-PdM-2026-02-04-01
pip install -r requirements.txt
python main.py
# http://localhost:8000/health
```

**Harnessあり (Node.js/Express):**
```bash
cd AI-Driven-PM-PdM-2026-02-04-03
npm install
npm start
# http://localhost:3000/health
```

## 関連リンク

- [Claude Code](https://claude.ai/claude-code)
- [前回の勉強会デモ (2026-01-09)](https://github.com/shigel/claude-code-webinar-demo-2026-01-09)

## ライセンス

MIT
