
from geopy.geocoders import Nominatim

geo = Nominatim(
    user_agent="alexandria_smart_navigator_ai201"
)

queries = [
    "Montaza Railway Station, Alexandria, Egypt",
    "El Montaza Railway Station, Alexandria, Egypt"
]

for query in queries:
    print("\nSearching:", query)

    try:
        place = geo.geocode(query, timeout=15)

        if place:
            print("Address:", place.address)
            print("Latitude:", place.latitude)
            print("Longitude:", place.longitude)
        else:
            print("Not found")

    except Exception as error:
        print("Error:", error)
