#!/usr/bin/env python3
"""GitBucket の ISSUE 本文とコメントを読み取り専用（GET のみ）で取得し、Markdown で出力する。

使い方:
    python3 fetch_issue.py 123              # REPOS の各リポジトリから #123 を探す
    python3 fetch_issue.py 123 --repo owner/repo
    python3 fetch_issue.py 123 --json       # JSON で出力

.env（カレントディレクトリから上にたどって最初に見つかったもの）か環境変数から読む:
    GITBUCKET_URL    例: https://gitbucket.example.com （/api/v3 は不要。付いていてもよい）
    GITBUCKET_TOKEN  個人アクセストークン
    REPOS            owner/repo をカンマ区切り。例: team/infra,team/app

トークンは出力しない。標準ライブラリだけで動く。
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def load_dotenv():
    """カレントディレクトリから上にたどって .env を探し、未設定の環境変数だけを埋める。"""
    for d in [Path.cwd(), *Path.cwd().parents]:
        f = d / ".env"
        if f.is_file():
            for line in f.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip().removeprefix("export ").strip()
                v = v.strip().strip('"').strip("'")
                os.environ.setdefault(k, v)
            return f
    return None


def api_base(url):
    url = url.rstrip("/")
    return url if url.endswith("/api/v3") else url + "/api/v3"


def get(base, path, token):
    """GET だけを送る。ほかのメソッドはこのスクリプトでは使わない。"""
    req = urllib.request.Request(base + path, method="GET")
    req.add_header("Authorization", f"token {token}")
    req.add_header("Accept", "application/json")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch(base, token, repo, number):
    owner, name = repo.split("/", 1)
    p = f"/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(name)}/issues/{number}"
    issue = get(base, p, token)
    comments = get(base, p + "/comments", token)
    return issue, comments


def user(o):
    return (o or {}).get("login", "不明")


def to_markdown(repo, issue, comments):
    out = [
        f"# {repo}#{issue.get('number')}: {issue.get('title', '')}",
        "",
        f"- 状態: {issue.get('state', '')}",
        f"- 作成: {issue.get('created_at', '')} by {user(issue.get('user'))}",
        f"- 更新: {issue.get('updated_at', '')}",
        f"- URL: {issue.get('html_url', '')}",
        f"- ラベル: {', '.join(l.get('name', '') for l in issue.get('labels') or []) or 'なし'}",
        "",
        "## 本文",
        "",
        issue.get("body") or "（本文なし）",
        "",
        f"## コメント（{len(comments)}件、古い順）",
    ]
    for i, c in enumerate(sorted(comments, key=lambda c: c.get("created_at", "")), 1):
        out += ["", f"### コメント {i}: {c.get('created_at', '')} by {user(c.get('user'))}", "", c.get("body") or ""]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("number", help="ISSUE 番号（#123 の形でもよい）")
    ap.add_argument("--repo", help="owner/repo。省略時は REPOS から探す")
    ap.add_argument("--json", action="store_true", help="JSON で出力する")
    a = ap.parse_args()

    load_dotenv()
    url, token = os.environ.get("GITBUCKET_URL"), os.environ.get("GITBUCKET_TOKEN")
    repos = [a.repo] if a.repo else [r.strip() for r in os.environ.get("REPOS", "").split(",") if r.strip()]
    missing = [k for k, v in (("GITBUCKET_URL", url), ("GITBUCKET_TOKEN", token), ("REPOS", repos)) if not v]
    if missing:
        sys.exit(f"エラー: {', '.join(missing)} が設定されていません。.env を確かめてください。")
    number = a.number.lstrip("#")
    if not number.isdigit():
        sys.exit(f"エラー: ISSUE 番号が数字ではありません: {a.number}")

    base = api_base(url)
    found, errors = [], []
    for repo in repos:
        if "/" not in repo:
            errors.append(f"{repo}: owner/repo の形ではありません")
            continue
        try:
            found.append((repo, *fetch(base, token, repo, number)))
        except urllib.error.HTTPError as e:
            errors.append(f"{repo}: HTTP {e.code}")
        except urllib.error.URLError as e:
            errors.append(f"{repo}: 接続できません（{e.reason}）")

    if not found:
        sys.exit(f"エラー: #{number} が見つかりませんでした。\n" + "\n".join(errors))
    if len(found) > 1:
        sys.exit(
            f"エラー: #{number} が複数のリポジトリにあります: {', '.join(f[0] for f in found)}\n"
            "--repo owner/repo で指定してください。"
        )
    repo, issue, comments = found[0]
    if a.json:
        print(json.dumps({"repo": repo, "issue": issue, "comments": comments}, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(repo, issue, comments))


if __name__ == "__main__":
    main()
