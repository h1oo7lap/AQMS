import requests, sys
sys.stdout.reconfigure(encoding='utf-8')
KEY = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'

# Test which stations are working (have valid AQI)
candidates = {
    '@13433': 'UBND Phường Điện Biên - Ba Đình',
    '@13442': 'Đầm Trấu - Bạch Đằng',
    '@13421': 'Mầm non Khương Trung - Thanh Xuân',
    '@13017': 'Tòa nhà Hồ Thành Công',
    '@13423': 'Mần non Tứ Liên - Tây Hồ',
    '@13020': 'UBND P.Tây Mỗ - Nam Từ Liêm',
}

for uid, label in candidates.items():
    try:
        r = requests.get(f'https://api.waqi.info/feed/{uid}/?token={KEY}', timeout=8).json()
        status = r.get('status')
        aqi = r.get('data', {}).get('aqi', '?')
        print(f'[{status}] AQI={aqi} | {uid} | {label}')
    except Exception as e:
        print(f'[ERROR] {uid} | {e}')
