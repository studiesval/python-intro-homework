import os

import requests


def parse_country(item):
    capitals = item.get("capitals") or []
    capital = "N/A"
    if capitals:
        capital = capitals[0].get("name") or "N/A"

    return {
        "name": item["names"]["common"],
        "capital": capital,
        "region": item.get("region") or "N/A",
        "population": item.get("population"),
    }


def fetch_countries():
    key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not key:
        raise SystemExit("Set RESTCOUNTRIES_API_KEY and try again.")

    url = "https://api.restcountries.com/countries/v5"
    headers = {"Authorization": f"Bearer {key}"}
    countries = []
    offset = 0
    more = True

    while more:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset,
        }
        try:
            response = requests.get(url, headers=headers, params=params, timeout=20)
            if response.status_code != 200:
                message = f"Could not load countries (HTTP {response.status_code})."
                if response.status_code == 401:
                    message += " Check your API key."
                raise SystemExit(message)

            data = response.json()["data"]
            page = data["objects"]
            more = data["meta"]["more"]
            if more and not page:
                raise SystemExit("Empty page. Could not load all countries.")
            for item in page:
                countries.append(parse_country(item))
            offset += 100
        except requests.exceptions.RequestException:
            raise SystemExit("Could not retrieve country data. Check your connection.")
        except (KeyError, TypeError, ValueError, AttributeError):
            raise SystemExit("Unexpected API response. Check the country fields.")

    return countries


def show_results(matches):
    if not matches:
        print("No countries found.")
    for country in matches:
        population = country["population"]
        number = "N/A" if population is None else f"{population:,}"
        print(f"{country['name']} - Capital: {country['capital']} | "
              f"Region: {country['region']} | Population: {number}")


def main():
    countries = fetch_countries()
    print(f"Loaded {len(countries)} countries.")
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            term = input("Search: ").strip().lower()
            matches = [c for c in countries if term in c["name"].lower()]
            show_results(matches)
        elif choice == "2":
            region = input("Region: ").strip().lower()
            matches = [c for c in countries if c["region"].lower() == region]
            matches.sort(key=lambda c: c["population"] or 0, reverse=True)
            show_results(matches)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
