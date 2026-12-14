import requests

try:
    response = requests.get("https://api.agify.io/?name=michael", timeout=15)
    response.raise_for_status()
    data = response.json()
    print("Name:", data.get("name", "Not available"))
    print("Predicted age:", data.get("age", "Not available"))
    print("Birthday:", data.get("birthday", "Not available"))
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
