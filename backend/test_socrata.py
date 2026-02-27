import requests

def test_socrata(city, domain, dataset):
    url = f"https://{domain}/resource/{dataset}.json?$limit=5"
    print(f"Testing {city} -> {url}")
    try:
        r = requests.get(url)
        if r.status_code == 200:
            data = r.json()
            print(f"  Success! Found {len(data)} records.")
            if data:
                print(f"  First Record: {data[0]}")
        else:
            print(f"  Failed: {r.status_code}")
    except Exception as e:
        print(f"  Error: {e}")

test_socrata("Chicago", "data.cityofchicago.org", "ydr8-5enu")
test_socrata("Dallas", "www.dallasopendata.com", "7htc-95uz")
test_socrata("New York", "data.cityofnewyork.us", "ipu4-2q9a")
