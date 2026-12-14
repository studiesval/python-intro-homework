import os

import requests

key = os.environ.get("RESTCOUNTRIES_API_KEY")
if not key:
    raise SystemExit("Set RESTCOUNTRIES_API_KEY and try again.")

url = "https://api.restcountries.com/countries/v5/region/Europe"
headers = {"Authorization": f"Bearer {key}"}
params = {"response_fields": "names.common,population"}

try:
    response = requests.get(url, headers=headers, params=params, timeout=15)
    response.raise_for_status()
    countries = response.json()["data"]["objects"]
    for country in countries[:10]:
        print(country["names"]["common"])
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
except (KeyError, TypeError):
    print("Unexpected country data.")
