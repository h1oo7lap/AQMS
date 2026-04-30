import requests, sys
sys.stdout.reconfigure(encoding='utf-8')
KEY = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'
url = f'https://api.waqi.info/map/bounds/?latlng=20.8,105.5,21.2,106.0&token={KEY}'
try:
    r = requests.get(url, timeout=10).json()
    if r.get('status') == 'ok':
        for s in r['data']:
            uid = s.get('uid')
            name = s.get('station', {}).get('name', 'Unknown')
            print(f'ID: @{uid} - {name}')
except Exception as e:
    print(f'Error: {e}')
