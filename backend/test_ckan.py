import requests
import json

def test_milwaukee_ckan():
    package_id = "buildingpermits"
    package_url = f"https://data.milwaukee.gov/api/3/action/package_show?id={package_id}"
    try:
        r = requests.get(package_url)
        r.raise_for_status()
        result = r.json().get('result', {})
        resources = result.get('resources', [])
        
        print(f"Found {len(resources)} resources in '{package_id}' package.")
        
        for res in resources:
            if res.get('datastore_active'):
                rid = res.get('id')
                print(f"--- ACTIVE RESOURCE: {res.get('name')} ({rid}) ---")
                search_url = "https://data.milwaukee.gov/api/3/action/datastore_search"
                sr = requests.get(search_url, params={'resource_id': rid, 'limit': 100})
                if sr.status_code == 200:
                    res_data = sr.json().get('result', {})
                    records = res_data.get('records', [])
                    print(f"  Records fetched: {len(records)}")
                    print(f"  Total records: {res_data.get('total')}")
                    if records:
                        print("  First 5 Descriptions:")
                        for i, rec in enumerate(records[:5]):
                            print(f"    {i+1}: {rec.get('work_description')}")
                else:
                    print(f"  FAILED: Status {sr.status_code}")
                    print(sr.text[:200])
        
    except Exception as e:
        print(f"ERROR: {e}")
        
    except Exception as e:
        print(f"ERROR: {e}")

def test_full_text():
    print("\n--- FULL TEXT SEARCH TEST ---")
    rid = "828e9630-d7cb-4224-960e-964eae916397"
    url = "https://data.milwaukee.gov/api/3/action/datastore_search"
    params = {
        'resource_id': rid,
        'q': 'roof',
        'limit': 5
    }
    r = requests.get(url, params=params)
    if r.status_code == 200:
        res_data = r.json().get('result', {})
        records = res_data.get('records', [])
        print(f"Found {len(records)} roofing records.")
        for i, rec in enumerate(records):
            print(f"Record {i+1}: {rec.get('address')} | {rec.get('work_description')}")
    else:
        print(f"Search failed: {r.status_code}")
        print(r.text[:200])

if __name__ == "__main__":
    test_full_text()
