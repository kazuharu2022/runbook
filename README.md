# technical-writer-JP

技術文書を書く・直す・レビューするための、日本語のスキル集です。12個のスキルが入っています。11個は元のプラグインを書き直したもの、1個（`gitbucket-issue-runbook`）はこのスキル集で追加したものです。

## 出典

このスキル集は、[riekelt/technical-writer](https://github.com/riekelt/technical-writer)（MIT ライセンス、Copyright (c) 2026 riekelt）の Claude Code プラグインをもとにしています。プラグインの形から通常のスキルの形に直し、内容を理解したうえで日本語の文書向けに書き直しました。元のライセンス文は `LICENSE` にあります。

元のプラグインとの主な違いは次のとおりです。

- 英語にしかないルール（冠詞、見出しの大文字の使い方など）は、日本語向けのルール（文体をそろえる、名詞を4つ以上つなげないなど）に置き換えました。英語のルールは `technical-writing/references/style.md` の最後に補足として残しています。
- 使ってはいけない表現の例は、日本語の文章でよく見かけるものに差し替えました。
- コマンド（`/prose-review`、`/ground-docs`）とサブエージェント（`prose-reviewer`、`doc-grounder`）は、通常のスキルには入れられないため、その手順を `reviewing-technical-prose` と `documenting-legacy-codebases` の本文に書き込みました。
- 評価用のテスト（`evals/`）とリリースの仕組みは含めていません。

## スキルの一覧

`skills/` の下に、スキルごとのフォルダがあります。どの技術文書でも `technical-writing` を使い、その上に種類に合うスキルを重ねます。

| スキル | 使うとき |
|---|---|
| `technical-writing` | 技術文書全般の共通ルール（必ず使う） |
| `writing-design-docs` | 提案書、RFC、設計書、仕様書、移行計画 |
| `recording-decisions` | ADR、決定ログ |
| `writing-changelogs` | 変更履歴、リリースノート |
| `writing-runbooks` | 手順書、セットアップ、トラブルシューティング、移行ガイド |
| `writing-issues` | チケット、バグ報告、受け入れ条件 |
| `writing-postmortems` | 障害の振り返り、原因分析 |
| `documenting-legacy-codebases` | 既存システムの文書をコードから作り直す |
| `diagramming-processes` | 業務やシステムの流れの図 |
| `documenting-contracts` | API リファレンス、メッセージやファイル形式 |
| `reviewing-technical-prose` | 文書のレビュー、書き直し、提出前の最終確認 |
| `gitbucket-issue-runbook` | GitBucket の ISSUE 番号から手順書を作り、`docs/` に保存する（追加） |

## 使い方

入れ方、ふだんの使い方、元のコマンドの代わりの頼み方、編集のルールは `CLAUDE.md` にまとめています。
