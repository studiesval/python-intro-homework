import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com", timeout=10)
    if response.status_code == 200:
        print(response.json())
    else:
        print("Error: HTTP", response.status_code)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server or read its response.")
