import requests
import json

url = 'https://data.milwaukee.gov/api/3/action/package_show?id=buildingpermits'
r = requests.get(url)
data = r.json()
resources = data.get('result', {}).get('resources', [])

for res in resources:
    rid = res.get('id')
    print(f"Name: {res.get('name')}")
    print(f"ID: {rid}")
    print(f"Active: {res.get('datastore_active')}")
    if res.get('datastore_active'):
        # Check count
        ds_url = 'https://data.milwaukee.gov/api/3/action/datastore_search'
        ds_r = requests.get(ds_url, params={'resource_id': rid, 'limit': 0})
        ds_res = ds_r.json()
        print(f"Total Records: {ds_res.get('result', {}).get('total')}")
    print("-" * 20)
