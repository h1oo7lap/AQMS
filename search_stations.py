import requests, sys
sys.stdout.reconfigure(encoding='utf-8')
token = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'
for kw in ['Hà Đông', 'Hoàng Mai', 'Nguyễn Duy Trinh', 'Mỗ Lao']:
    print(f"--- Search: {kw} ---")
    url = f'https://api.waqi.info/search/?keyword={kw}&token={token}'
    r = requests.get(url).json()
    if r.get('status') == 'ok':
        for s in r['data']:
            print(f"UID: {s['uid']}, AQI: {s['aqi']}, Name: {s['station']['name']}")
    print()
