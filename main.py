import requests
from datetime import datetime
from datetime import timezone, timedelta

def send_discord_message(message_text):
    webhook_url = "https://discord.com/api/webhooks/1468045185962475644/Fys1JUlP_In_SFcNgoLH2Em1S5hha6dnEKZwIOiRqS_ZjnL9yjNGEarpYrNcP3dbOeB_"

    payload = {
        "content": message_text
    }

    response = requests.post(webhook_url, json=payload)

    if response.status_code == 204:
        print("📲 Discordに通知しました！")
    else:
        print("❌ Discord送信失敗:", response.text)


def get_current_location():
    try:
        # IPアドレスから位置情報を取得するサービスを利用
        # 場所はこのpythonスクリプトを動かしているところになるので、クライアント(モバイル端末側)ではない
        response = requests.get('https://ipinfo.io/json')
        data = response.json()
        
        # "35.6895,139.6917" のような形式で返ってくるので分割
        location = data['loc'].split(',')
        lat = location[0]
        lng = location[1]
        city = data.get('city', '不明')
        
        print(f"📍 現在地を特定しました: {city}付近 (緯度:{lat}, 経度:{lng})")
        return lat, lng
    except:
        print("❌ 位置情報の取得に失敗しました。デフォルト（東京）を使用します。")
        return "35.6895", "139.6917"

# あとはこれをご自身の日没判定コードに組み込むだけ！
lat, lng = get_current_location()

def check_sunset(lat,lng):
    # 1. 緯度・経度を設定
    print(f"緯度を取得しました{lat}度")
    print(f"経度を取得しました{lng}度")
    
    # 2. 日没時間を取得するAPIに問い合わせ
    url = f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lng}&formatted=0"
    
    print("🌅 太陽の動きを確認中...")
    response = requests.get(url)
    data = response.json()
    
    # 3. 取得した時刻を日本時間に変換
    # APIはUTC（世界標準時）なので、日本時間なら+9時間する。
    sunset_utc = data['results']['sunset']
    # 文字列から時刻データに変換
    sunset_dt = datetime.fromisoformat(sunset_utc).astimezone(timezone(timedelta(hours=9)))

    print(f"今日の日没は {sunset_dt.strftime('%H:%M:%S')} です。")

    # 4. 現在時刻と比較して判定
    now = datetime.now().astimezone()
    
    if now > sunset_dt:
        send_discord_message("🌇 日没しました。外はもう暗いです。早く帰ってください！")
        print("\n【警告】外はもう暗いです。")


if __name__ == "__main__":
    check_sunset(lat,lng)
    while True:
        cmd = input("送信テストする？ (y/n/exit): ").lower()
        if cmd == "y":
            send_discord_message("💡 強制テスト送信です")
            print("テスト送信完了")
        elif cmd == "exit":
            break