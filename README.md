# AIGYM - 日本を生成AI強国に

Flask（バックエンド）とHTML/CSS/JavaScript（フロントエンド）を使用したホームページサーバーです。

## 機能

- レスポンシブデザイン
- スムーススクロール
- お問い合わせフォーム
- モバイル対応ナビゲーション
- アニメーション効果

## セットアップ

1. 必要なパッケージをインストール:
```bash
pip install -r requirements.txt
```

2. アプリケーションを起動:
```bash
python app.py
```

3. ブラウザで `http://localhost:5000` にアクセス

## ファイル構造

```
.
├── app.py                 # Flaskアプリケーション
├── requirements.txt       # 依存パッケージ
├── templates/
│   └── index.html        # ホームページHTML
└── static/
    ├── css/
    │   └── style.css     # スタイルシート
    └── js/
        └── script.js     # JavaScriptファイル
```

## APIエンドポイント

- `GET /` - ホームページ
- `POST /api/contact` - お問い合わせフォーム送信
- `GET /api/services` - サービス情報取得
- `GET /api/stats` - 統計情報取得