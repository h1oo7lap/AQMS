import requests, sys, json
sys.stdout.reconfigure(encoding='utf-8')
KEY = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'

keywords = [
    'Ha Dong Mo Lao',
    'Nguyen Duy Trinh Hoang Mai',
    'Chi cuc BVMT'
]

for kw in keywords:
    print(f"--- Search: {kw} ---")
    url = f'https://api.waqi.info/search/?keyword={kw}&token={KEY}'
    r = requests.get(url).json()
    if r.get('status') == 'ok':
        for s in r['data']:
            uid = s.get('uid')
            aqi = s.get('aqi')
            name = s.get('station', {}).get('name')
            print(f"UID: {uid}, AQI: {aqi}, Name: {name}")
    else:
        print("Error or no results")
    print()
