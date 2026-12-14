import requests

try:
    response = requests.get("https://api.agify.io/?name=michael", timeout=15)
    print("Status code:", response.status_code)
    print("Response:", response.json())
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
