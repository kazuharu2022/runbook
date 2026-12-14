# technical-writer-JP

技術文書を書く・直す・レビューするための日本語スキル集です。[riekelt/technical-writer](https://github.com/riekelt/technical-writer)（MIT ライセンス）のプラグインを、通常のスキルにして日本語で書き直したものです。出典と元との違いは `README.md` にあります。

## 構成

```
technical-writer-JP/
  CLAUDE.md            # このファイル（構成、使い方、編集のルール）
  README.md            # 出典、元との違い、スキルの一覧、入れ方
  LICENSE              # 元のリポジトリの MIT ライセンス
  .env.example         # GitBucket の接続設定の見本（.env にコピーして使う）
  .gitignore           # .env をコミットしないための設定
  docs/                # ISSUE から作った手順書の保存先（[ISSUE番号]_[手順書名].md）
  skills/
    technical-writing/           # 土台。すべての技術文書で使う共通ルール
      SKILL.md
      references/
        style.md                 # 文、言葉づかい、使ってはいけない表現、書式
        truth.md                 # 出典、確かさの段階、文書を正しく保つ方法
    writing-design-docs/         # 提案書、RFC、設計書、仕様書、移行計画
    recording-decisions/         # ADR、決定ログ
    writing-changelogs/          # 変更履歴、リリースノート、引き継ぎ報告
    writing-runbooks/            # 手順書、トラブルシューティング、移行ガイド
    writing-issues/              # チケット、バグ報告、受け入れ条件
    writing-postmortems/         # 障害の振り返り、原因分析
    documenting-legacy-codebases/ # 既存システムの文書をコードから作り直す
    diagramming-processes/       # 業務やシステムの流れの図
    documenting-contracts/       # API リファレンス、メッセージ、ファイル形式
    reviewing-technical-prose/   # レビュー、書き直し、提出前の最終確認
    gitbucket-issue-runbook/     # GitBucket の ISSUE から手順書を作る（このスキル集で追加）
      SKILL.md
      scripts/fetch_issue.py     # ISSUE の本文とコメントを読み取り専用で取得する
```

スキル同士の関係は次のとおりです。

- `technical-writing` が土台で、ほかの10個はすべてこれを前提にしています。技術文書を書くときは、`technical-writing` と、文書の種類に合うスキルを両方使います。
- どの文書も、出す前に `reviewing-technical-prose` のチェックリストで確かめます。
- `gitbucket-issue-runbook` は、ISSUE を読み取って `writing-runbooks` の形で手順書を作ります。
- `documenting-legacy-codebases` は、`documenting-contracts`（API リファレンス）、`diagramming-processes`（流れの図）、`reviewing-technical-prose`（レビュー）を中で使います。

## 使い方

### 入れ方

- **Claude Code**: `skills/` の中の各フォルダを `~/.claude/skills/`（自分のすべての作業で使う）か、対象リポジトリの `.claude/skills/`（そのリポジトリだけで使う）にコピーします。`skills/` の中のフォルダはすべてコピーしてください。一部だけだと、スキル同士の参照が切れます。
- **claude.ai**: 各フォルダを ZIP にして、設定のスキル画面からアップロードします。

### ふだんの使い方

技術文書を頼むと、スキルの説明文をもとに自動で読み込まれます。たとえば「この機能の設計書を書いて」「障害の振り返りをまとめて」と頼むだけで使われます。確実に使わせたいときは、`/technical-writing` や `/writing-design-docs` のようにスキル名で呼び出します。

### 元のコマンドの代わり

元のプラグインにあった2つのコマンドは、次のように頼むと同じ作業になります。

| 元のコマンド | 代わりの頼み方 | 使われるスキル |
|---|---|---|
| `/prose-review [ファイル]` | 「`docs/design.md` を第三者の目でレビューして」。ファイルを指定しなければ、作業中に変更したマークダウンが対象になります。 | `reviewing-technical-prose` の「第三者の目でのレビュー」 |
| `/ground-docs [パス]` | 「`src/` のコードから文書一式を作って」「このリポジトリの古い文書をコードに合わせて作り直して」 | `documenting-legacy-codebases` の「作業の進め方」 |

レビューは、Claude が読み取り専用のサブエージェントを立ててレビュー役を任せます（使えない環境では、Claude 自身が同じ手順で行います）。結果は合格（PASS）か、直すべき指摘の一覧で返ってきます。レビューの中では文書を直さないので、直してほしいときはあとで「指摘を直して」と頼みます。直したファイルは、もう一度レビューが必要です。

既存システムの文書化では、Claude はまずシステム全体を数え、文書一式の構成案を見せて了承を待ちます。了承すると、部分ごとに確かめとレビューを進め、`docs/coverage.md`（進み具合の台帳）を更新していきます。途中で止まっても、台帳を見れば続きから再開できます。

### ISSUE 番号から手順書を作る

**このフォルダで「#123」のように ISSUE 番号を指定されたら、`skills/gitbucket-issue-runbook/SKILL.md` を読み、その手順に従って手順書を作る。** 手順書は `technical-writing` と `writing-runbooks` のルールで書き、`./docs/[ISSUE番号]_[手順書名].md` に保存する。

頼み方の例:

- 「#123」「#123 の手順書を作って」
- 「infra#123」（`REPOS` に複数のリポジトリがあり、どれか指定したいとき）

準備として、`.env.example` を `.env` にコピーし、`GITBUCKET_URL`、`GITBUCKET_TOKEN`、`REPOS` を書き込んでおきます。GitBucket には読み取り（GET）しか行わないので、ISSUE が書き換わることはありません。できた手順書は ISSUE の記録から作った下書きなので、担当者が実際にたどって確かめてから確定版にします。

ほかのフォルダでも同じことをしたいときは、`skills/` の中のフォルダをすべてそのフォルダの `.claude/skills/` にコピーし、そのフォルダに `.env` を置きます。

### ほかのリポジトリで確実に使わせる

文書をよく書くリポジトリでは、そのリポジトリの CLAUDE.md に次の一行を足しておくと、技術文書のたびに確実に使われます。

```markdown
- 技術文書（README、設計書、手順書、変更履歴、チケットなど）を書く・直すときは、technical-writing スキルと、文書の種類に合うスキルを使う。
```

## このスキル集を編集するときのルール

- **スキル名（フォルダ名と、SKILL.md の `name`）は英語のまま変えません。** スキル同士が名前で呼び合っているため、変えると参照が切れます。名前を変えるときは、全ファイルの参照も一緒に直します。
- **本文は「です・ます調」で、専門家でなくても分かる言葉で書きます。** 直訳はせず、日本語の文書に合う形に書き直します。
- **説明文（`description`）は、いつ使うスキルかが分かるように書きます。** Claude はこの説明文を見て、スキルを使うかどうかを決めます。
- **このスキル集自身のルールに従います。** ダッシュ（—、―、–）を使わない、同じ事実は一か所にだけ書く、などです。ルールを足すときは、関係する場所が一つだけになるようにし、ほかからは参照します。
- **英語にしかないルールは、`technical-writing/references/style.md` の最後の「英語で書く文書の補足」にまとめます。**
- 編集したら、各 SKILL.md のフロントマター（先頭の `---` で囲まれた部分）が正しい YAML になっているか確かめます。
- 元のリポジトリの更新を取り込むときは、差分を読み、同じ考え方で日本語に書き直して反映します。
