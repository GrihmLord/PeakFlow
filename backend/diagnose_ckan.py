import requests
import json

rid = '828e9630-d7cb-42e4-960e-964eae916397'
url = 'https://data.milwaukee.gov/api/3/action/datastore_search'

def test_q():
    print("Testing with q='ROOF', offset=0, limit=100...")
    params = {'resource_id': rid, 'q': 'ROOF', 'limit': 100, 'offset': 0}
    r = requests.get(url, params=params)
    print(f"Status: {r.status_code}")
    res = r.json()
    print(f"Total reported: {res.get('result', {}).get('total')}")
    records = res.get('result', {}).get('records', [])
    print(f"Records returned: {len(records)}")

def test_no_q():
    print("\nTesting without q...")
    params = {'resource_id': rid, 'limit': 5}
    r = requests.get(url, params=params)
    print(f"Status: {r.status_code}")
    res = r.json()
    print(f"Total reported: {res.get('result', {}).get('total')}")
    records = res.get('result', {}).get('records', [])
    print(f"Records returned: {len(records)}")
    if records:
        print(f"First record keys: {list(records[0].keys())}")

if __name__ == "__main__":
    test_q()
    test_no_q()
