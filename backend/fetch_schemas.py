import requests
import json
import traceback

cities = {
    "Chicago": {"domain": "data.cityofchicago.org", "dataset": "ydr8-5enu"},
    "Dallas": {"domain": "www.dallasopendata.com", "dataset": "7htc-95uz"},
    "New York": {"domain": "data.cityofnewyork.us", "dataset": "ipu4-2q9a"}
}

schemas = {}

for city, info in cities.items():
    url = f"https://{info['domain']}/resource/{info['dataset']}.json?$limit=1"
    try:
        r = requests.get(url)
        data = r.json()
        if isinstance(data, list) and len(data) > 0:
            schemas[city] = data[0]
        else:
            schemas[city] = {"error": "Not a list or empty", "data": data}
    except Exception as e:
        schemas[city] = {"error": str(e), "traceback": traceback.format_exc()}

with open("socrata_schemas_pretty.txt", "w") as f:
    json.dump(schemas, f, indent=2)

print("Schemas written to socrata_schemas_pretty.txt")
