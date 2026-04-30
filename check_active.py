import requests, sys
sys.stdout.reconfigure(encoding='utf-8')
token = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'
url = f'https://api.waqi.info/map/bounds/?latlng=20.8,105.6,21.2,106.0&token={token}'
r = requests.get(url).json()
if r.get('status') == 'ok':
    for s in r['data']:
        uid = s['uid']
        name = s['station']['name']
        aqi = s['aqi']
        print(f"UID: {uid}, AQI: {aqi}, Name: {name}")
