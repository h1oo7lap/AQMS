import requests, re
urls = [
    'https://aqicn.org/station/vietnam-h%C3%A0-n%E1%BB%99i-ha-dong-mo-lao/',
    'https://aqicn.org/station/vietnam-hoa%CC%80ng-mai-ph%E1%BB%91-nguy%E1%BB%85n-duy-trinh/'
]
for url in urls:
    try:
        r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        # Search for "idx":1234 or id:1234
        m = re.search(r'"idx":(\d+)', r.text)
        if m:
            print(f"{url} -> UID: {m.group(1)}")
        else:
            # Try searching for the uid in the JSON block
            m = re.search(r'idx\s*:\s*(\d+)', r.text)
            if m:
                print(f"{url} -> UID: {m.group(1)}")
            else:
                print(f"{url} -> Not Found")
    except Exception as e:
        print(f"{url} -> Error: {e}")
