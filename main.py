from maps_scraper import GoogleMapsScraper
from utils import save_csv

def main():
    business = input("Enter business type (e.g. hotel): ")
    location = input("Enter location (e.g. Pokhara): ")
    limit = int(input("How many results? "))

    query = f"{business} in {location}"

    scraper = GoogleMapsScraper()
    scraper.search(query)

    print("\n📍 RESULTS:\n")
    data = scraper.get_details(limit)
    scraper.close()
    save_csv(data, f"{business}_{location}.csv")


    print(f"\n✅ Total businesses found: {len(data)}")
    scraper.close()

if __name__ == "__main__":
    main()
