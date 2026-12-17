# Jamesquote

ウィリアム・ジェームズ（William James, 1842-1910）の検証可能な引用・主要著作・思想キーワードをまとめたツール。保留案 #166 の実装です。

## 機能
- トップページで「今日の引用」を表示（日付で決定的に選ばれ、毎日同じ日には同じ引用が出ます。引用文コピー付き）
- ランダム表示（`/random`）
- 引用一覧（`/list`、全30件）
- キーワード検索（`/search?q=...`、英語原文・日本語訳・出典を対象）
- 思想キーワード解説（`/concepts`：プラグマティズム／根本的経験論／意識の流れ／宗教的経験／真理観／信じる意志／多元的宇宙／習慣）
- 著作リスト（`/works`：主要著作と刊行年）
- JSON API：`/api/quotes`、`/api/daily`、`/api/random`、`/healthz`

## データについて
- 引用はすべてジェームズ自身の著作・講演・書簡から取り、出典（著作名・年、必要に応じて章・講演名）を各引用に明記しています。
- 原典はパブリックドメインです（ジェームズは1910年没）。
- 引用文の裏取りは Wikiquote の William James 項目（2026-12-17 確認）を主な照合先とし、裏取りできない有名言は収録していません。「違いを生まない違いは違いではない」など、二次資料経由でしか確認できない言は伝承扱いになるため本収録からは外しています。
- 日本語訳は本プロジェクトによる独自訳です（既存の邦訳書の本文は転載していません）。

## 動かし方
```bash
pip install -r requirements.txt
python app.py
# http://localhost:5000
```

Render では `render.yaml` を使います（build: `pip install -r requirements.txt` / start: `gunicorn app:app` / health check: `/healthz`）。

## テスト
```bash
python -m pytest tests/
```

## ライセンス
コードは MIT License（`LICENSE` 参照）。引用原文はパブリックドメイン、日本語訳は本プロジェクトの独自訳です。
