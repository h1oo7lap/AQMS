import requests, sys, json
sys.stdout.reconfigure(encoding='utf-8')
KEY = 'aad13a68f7255fbb9145f7cca67b7ff48564849e'

# Search by keyword
for keyword in ['hanoi', 'ha noi', 'pham', 'dong da', 'ba dinh', 'hoan kiem', 'long bien', 'cau giay', 'nam tu liem']:
    url = f'https://api.waqi.info/search/?token={KEY}&keyword={keyword}'
    r = requests.get(url, timeout=10).json()
    if r.get('status') == 'ok':
        for s in r['data']:
            uid = s.get('uid')
            name = s.get('station', {}).get('name', 'Unknown')
            country = s.get('station', {}).get('country', '')
            if 'VN' in country or 'vietnam' in name.lower() or 'hanoi' in name.lower() or 'ha noi' in name.lower():
                print(f'ID: @{uid} | {name}')
