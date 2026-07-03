# SmartFit Series — Official Website

Canva アプリ「SmartFit Series by FitEngine™」の公式サイトです。  
Canva 申請に必要な Privacy / Terms / Support の URL も含みます。

## アセット

| ファイル | 用途 |
|---------|------|
| `assets/logo-series-icon.png` | ヘッダー・favicon（シリーズアイコン） |
| `assets/logo-series-hero.png` | ヒーロー右側の大きいアイコン |
| `assets/logo-series-lockup.png` | アイコン＋SmartFit Series＋タグライン |
| `assets/logo-text.png` / `logo-box.png` / `logo-line.png` | 各アプリの T / B / L ロゴ |
| `assets/series-logo-source.png` | 元画像（シリーズアイコンのみ・透明背景用ソース） |

元画像を差し替える場合は新しい PNG を `assets/series-logo-source.png` にコピーし、`python3 scripts/crop_series_logo.py` を実行してください。

## ページ構成

| ファイル | URL 例 | 用途 |
|---------|--------|------|
| `index.html` | `/` | ランディングページ |
| `privacy.html` | `/privacy.html` | プライバシーポリシー |
| `terms.html` | `/terms.html` | 利用規約 |
| `support.html` | `/support.html` | サポート・問い合わせ |

## ローカルプレビュー

```bash
cd website
python3 -m http.server 5500
```

ブラウザで http://localhost:5500 を開きます。

## 公開前に差し替える項目

- 各アプリの Canva ストア URL（公開後、`index.html` のボタンを `Try it in Canva` に更新）
- Google Form の問い合わせ先（必要に応じて `support.html` 内のフォーム URL を更新）

## デプロイ例

- **GitHub Pages** — `website/` を公開ブランチに配置
- **Cloudflare Pages** — ビルド不要、静的ホスティング
- **Canva Website Builder** — 同デザインを Canva 上で再現しても可

## Canva Developer Portal 登録

Details に以下を登録します。

- Company website: トップページ URL
- Privacy policy URL
- Terms and conditions URL
- Support URL

すべてログイン不要・モバイル閲覧可能である必要があります。
