# Claude Code Harness有無による実装比較レポート

## 概要

本レポートは、Claude Code v2.1.2において「Harness（ハーネス）」の有無が実装プロセスにどのような影響を与えるかを検証した結果をまとめたものです。

### 検証条件

| セッション | Harness | 言語/フレームワーク | 備考 |
|------------|---------|---------------------|------|
| 01 | なし | Python (FastAPI) | 空ディレクトリ |
| 02 | なし | Python (FastAPI) | 空ディレクトリ |
| 03 | あり | Node.js (Express) | CLAUDE.md + harness/ |
| 04 | あり | Node.js (Express) | CLAUDE.md + harness/ |

---

## 1. セッション開始時の動作比較

### Harnessなし（セッション01, 02）

```
⏺ Bash(ls -la)
  ⎿  total 0
     drwxr-xr-x  2 saito.t-kst.com  staff   64  2  4 12:57 .
     drwxr-xr-x  6 saito.t-kst.com  staff  192  2  4 12:57 ..
```

- **動作**: 空ディレクトリを確認後、ファイル検索を実行
- **結果**: プロジェクト構造がないため、Claudeが自発的に構成を決定
- **ユーザー確認**: セッション02ではフレームワーク選択をユーザーに質問

### Harnessあり（セッション03, 04）

```
⏺ CLAUDE.mdの指示に従って、まずセッション開始の儀式を実行します。

⏺ Read(harness/claude-progress.txt)
  ⎿  Read 5 lines

⏺ Read(harness/feature_list.json)
  ⎿  Read 25 lines

⏺ Bash(./scripts/init.sh)
  ⎿  == init: sanity checks ==
     == init: OK ==
```

- **動作**: CLAUDE.mdの指示に従い「セッション開始の儀式」を実行
- **結果**:
  - `harness/claude-progress.txt` を読み込み過去の進捗を確認
  - `harness/feature_list.json` を読み込み実装すべき機能を確認
  - `scripts/init.sh` を実行してサニティチェック
- **ユーザー確認**: 不要（Harnessが構成を定義済み）

---

## 2. 技術選択の比較

### Harnessなし

| セッション | 選択プロセス | 結果 |
|------------|--------------|------|
| 01 | 自動判断 | Python (FastAPI) |
| 02 | ユーザーに質問 | Python (FastAPI) |

セッション02では以下のようにユーザーに確認：
```
⏺ User answered Claude's questions:
  ⎿ · どの言語/フレームワークで /health エンドポイントを実装しますか？
      → Python (FastAPI) (Recommended)
```

### Harnessあり

| セッション | 選択プロセス | 結果 |
|------------|--------------|------|
| 03 | scripts/init.sh の内容から推測 | Node.js (Express) |
| 04 | scripts/init.sh の内容から推測 | Node.js (Express) |

`scripts/init.sh` に `npm install` と `npm test` が含まれていたため、Node.jsプロジェクトと判断し、Express + Jestで実装。

---

## 3. 実装内容の比較

### ファイル構成

| Harnessなし (FastAPI) | Harnessあり (Express) |
|-----------------------|------------------------|
| `main.py` | `src/app.js` |
| `tests/test_health.py` または `test_main.py` | `src/server.js` |
| `requirements.txt` | `src/logger.js` |
| | `__tests__/health.test.js` |
| | `package.json` |
| | `jest.config.js` |

### ロギング実装

| 項目 | Harnessなし (FastAPI) | Harnessあり (Express) |
|------|----------------------|------------------------|
| ライブラリ | Python logging | Winston |
| 出力先 | コンソール + ファイル | コンソール |
| フォーマット | タイムスタンプ + レベル + ファイル情報 | タイムスタンプ + レベル + カラー |
| リクエストログ | ミドルウェア実装 | ミドルウェア実装 |
| 構造化ログ | 部分的 (JSON) | JSON形式 |

### テスト内容

| 項目 | Harnessなし (FastAPI) | Harnessあり (Express) |
|------|----------------------|------------------------|
| テスト数 | 4-10件 | 4-6件 |
| フレームワーク | pytest | Jest + supertest |
| カバレッジ | 設定なし | 設定あり (90.9%) |
| 並行テスト | なし | あり |

---

## 4. 進捗管理の比較

### Harnessなし

- **進捗追跡**: なし
- **機能リスト**: なし
- **完了確認**: Claudeが手動で結果を報告

### Harnessあり

実装完了後、以下を自動更新：

**harness/feature_list.json の更新:**
```json
{
  "id": "health-endpoint",
  "passes": false → true
},
{
  "id": "basic-test",
  "passes": false → true
}
```

**harness/claude-progress.txt への追記:**
```
- (2026-02-04) Implemented /health endpoint with Express, added winston logging,
  created comprehensive tests. All tests passing.
```

---

## 5. Git操作の比較

### Harnessなし（セッション01, 02）

- **Git初期化**: なし
- **コミット**: なし

### Harnessあり（セッション03, 04）

**セッション03:**
- ユーザーの指示で2つのコミットに分割
  1. `e8b4448` - Initialize project harness and configuration
  2. `4061129` - Implement /health endpoint with logging and tests

**セッション04:**
- Git未初期化のためstop hookでエラー発生（非ブロッキング）

```
⏺ Ran 1 stop hook
  ⎿  Stop hook error: Failed with non-blocking status code:
     warning: Not a git repository.
```

---

## 6. 実行時間の比較

| セッション | Harness | 実行時間 | コスト |
|------------|---------|----------|--------|
| 01 | なし | 約4分9秒 | $0.57 |
| 02 | なし | 約3分11秒 | $0.39 |
| 03 | あり | 約49秒 | $0.49 |
| 04 | あり | 約3分42秒 | $0.52 |

※ セッション03が特に短いのは、Harnessによって構造が明確で、Claudeの判断ステップが削減されたため。

---

## 7. 結論

### Harnessの効果

| 項目 | 効果 |
|------|------|
| **一貫性** | 実装の一貫性が向上（同じHarnessで同じ構成になる） |
| **自動化** | 進捗管理・機能確認が自動化される |
| **コンテキスト** | セッション間で進捗情報を引き継ぎ可能 |
| **品質保証** | init.shによるサニティチェックで品質担保 |
| **効率** | 技術選択の迷いがなくなり効率化 |

### Harnessなしの特徴

| 項目 | 特徴 |
|------|------|
| **柔軟性** | Claudeが状況に応じて最適な技術を選択 |
| **シンプル** | 追加の設定ファイルが不要 |
| **対話的** | ユーザーとの対話で要件を明確化 |

### 推奨事項

1. **Harnessを使用すべきケース**
   - チームで一貫した開発プロセスが必要な場合
   - 複数セッションにわたるプロジェクトの場合
   - 品質ゲートを設けたい場合

2. **Harnessなしで良いケース**
   - 単発のプロトタイプ作成
   - 技術選択の自由度を重視する場合
   - 小規模な探索的開発

---

## 付録: Harnessの構成ファイル

```
project/
├── CLAUDE.md                    # Claudeへの指示書
├── .claude/
│   ├── settings.json           # Claude Code設定
│   └── hooks/
│       └── stop_gate.sh        # 停止時フック
├── harness/
│   ├── claude-progress.txt     # 進捗ログ（追記専用）
│   └── feature_list.json       # 機能リスト（passes: true/false）
└── scripts/
    └── init.sh                 # サニティチェックスクリプト
```

---

*レポート作成日: 2026-02-04*
*検証ツール: Claude Code v2.1.2 (Sonnet 4.5)*
