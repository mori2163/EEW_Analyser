import requests
import time
import os
from datetime import datetime, timedelta

# --- 設定 ---
START_TIME = "2025-11-25 18:00:30" # 地震発生少し前から
DURATION_SEC = 1                # サーバーに負担をかけないよう注意！！！！
SAVE_DIR = "kyoshin_data_kumamoto" # 保存先フォルダ

# --- URLテンプレート ---
# EEW情報 (JSON)
URL_EEW = "http://www.kmoni.bosai.go.jp/webservice/hypo/eew/{time}.json"
# リアルタイム震度 (画像)
URL_IMG = "http://www.kmoni.bosai.go.jp/data/map_img/RealTimeImg/jma_s/{date}/{time}.jma_s.gif"

def download_file(url, filepath):
    try:
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"OK: {filepath}")
        elif response.status_code == 404:
            # EEWが出ていない時は404になることがあるのでエラーではない
            pass 
        else:
            print(f"Error {response.status_code}: {url}")
    except Exception as e:
        print(f"Failed: {e}")

def main():
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)

    # 開始時刻をdatetimeオブジェクトに変換
    current_time = datetime.strptime(START_TIME, "%Y-%m-%d %H:%M:%S")

    print(f"Start downloading data to '{SAVE_DIR}'...")
    print("※ サーバー負荷軽減のため、ゆっくりダウンロードします。中断しないでください。")

    for _ in range(DURATION_SEC):
        # 時刻フォーマット生成
        time_str = current_time.strftime("%Y%m%d%H%M%S")
        date_str = current_time.strftime("%Y%m%d")

        # 1. EEW JSONの取得
        eew_url = URL_EEW.format(time=time_str)
        eew_path = os.path.join(SAVE_DIR, f"eew_{time_str}.json")
        download_file(eew_url, eew_path)

        # 2. 震度画像の取得
        img_url = URL_IMG.format(date=date_str, time=time_str)
        img_path = os.path.join(SAVE_DIR, f"img_{time_str}.gif")
        download_file(img_url, img_path)

        # 次の1秒へ
        current_time += timedelta(seconds=1)
        
        # 少し待機
        time.sleep(0.3) 

    print("完了しました。")

if __name__ == "__main__":
    main()