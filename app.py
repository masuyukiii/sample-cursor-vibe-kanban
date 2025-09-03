from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# ホームページのルート
@app.route('/')
def index():
    return render_template('index.html')

# お問い合わせAPIエンドポイント
@app.route('/api/contact', methods=['POST'])
def contact():
    """お問い合わせフォームの処理"""
    try:
        data = request.get_json()
        
        # バリデーション
        required_fields = ['name', 'email', 'message']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'status': 'error',
                    'message': f'{field}は必須です'
                }), 400
        
        # メールアドレスの簡易バリデーション
        if '@' not in data['email']:
            return jsonify({
                'status': 'error',
                'message': '有効なメールアドレスを入力してください'
            }), 400
        
        # 実際の環境では、ここでメール送信やデータベース保存を行います
        # 今回はログに出力するだけの実装
        print(f"お問い合わせを受信しました:")
        print(f"名前: {data['name']}")
        print(f"メール: {data['email']}")
        print(f"会社名: {data.get('company', 'なし')}")
        print(f"種別: {data.get('inquiry_type', 'その他')}")
        print(f"メッセージ: {data['message']}")
        print(f"受信日時: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 50)
        
        # 成功レスポンス
        return jsonify({
            'status': 'success',
            'message': 'お問い合わせを受け付けました。担当者より連絡させていただきます。'
        }), 200
        
    except Exception as e:
        print(f"エラーが発生しました: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'サーバーエラーが発生しました'
        }), 500

# AIサービス情報を返すAPI（サンプル）
@app.route('/api/services', methods=['GET'])
def get_services():
    """利用可能なAIサービスの情報を返す"""
    services = [
        {
            'id': 1,
            'name': 'ChatGPT統合サービス',
            'description': 'OpenAIのChatGPTをビジネスに統合',
            'features': ['カスタマーサポート', 'コンテンツ生成', 'データ分析'],
            'price': '月額50,000円〜'
        },
        {
            'id': 2,
            'name': '画像生成AIサービス',
            'description': 'DALL-E、Stable Diffusionを活用した画像生成',
            'features': ['商品画像生成', 'デザイン支援', 'マーケティング素材'],
            'price': '月額30,000円〜'
        },
        {
            'id': 3,
            'name': 'AI翻訳・要約サービス',
            'description': '多言語対応の高精度翻訳と文書要約',
            'features': ['リアルタイム翻訳', '文書要約', '多言語対応'],
            'price': '月額20,000円〜'
        }
    ]
    
    return jsonify({
        'status': 'success',
        'services': services
    })

# 統計情報を返すAPI（サンプル）
@app.route('/api/stats', methods=['GET'])
def get_stats():
    """AIGYMの統計情報を返す"""
    stats = {
        'companies': 10000,
        'projects': 50000,
        'satisfaction': 95,
        'active_users': 25000,
        'ai_models': 15,
        'languages_supported': 20
    }
    
    return jsonify({
        'status': 'success',
        'stats': stats
    })

# エラーハンドリング
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'status': 'error',
        'message': 'ページが見つかりません'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'status': 'error',
        'message': 'サーバーエラーが発生しました'
    }), 500

if __name__ == '__main__':
    # 本番環境用の設定
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)