import requests, sys, re, json
sys.stdout.reconfigure(encoding='utf-8')
KEY = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'

# Use WAQI map API to get all Hanoi stations
url = f'https://api.waqi.info/map/bounds/?latlng=20.8,105.6,21.3,106.0&token={KEY}'
r = requests.get(url, timeout=10).json()
if r.get('status') == 'ok':
    for s in r['data']:
        uid  = s.get('uid')
        aqi  = s.get('aqi', '?')
        name = s.get('station', {}).get('name', '?')
        if any(kw in name.lower() for kw in ['mo lao', 'ha dong', 'hoang mai', 'duy trinh', 'nguyen duy']):
            print(f'uid={uid}  aqi={aqi}  {name}')
