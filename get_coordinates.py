
from geopy.geocoders import Nominatim
import json
import time
import os

# أسماء المناطق والبدائل اللي نجربها
stations = {
    "Misr": ["Misr Railway Station, Alexandria, Egypt"],
    "Bab Sharq": ["Bab Sharq, Alexandria, Egypt"],
    "El Hadra": [
        "El Hadra, Alexandria, Egypt",
        "Al Hadra, Alexandria, Egypt",
        "Hadra, Alexandria Governorate, Egypt"
    ],
    "Sporting": ["Sporting, Alexandria, Egypt"],
    "Sidi Gaber": ["Sidi Gaber Railway Station, Alexandria, Egypt"],
    "Kafr Abdo": ["Kafr Abdo, Alexandria, Egypt"],
    "El Zahiria": [
        "El dahiria, Alexandria, Egypt",
        "El Zahiria, Alexandria, Egypt",
        "Al Zahiriyah, Alexandria, Egypt"
    ],
    "El Souq": ["El Souq, Alexandria, Egypt"],
    "Ghebrial": [
        "Ghebrial, Alexandria, Egypt",
        "Gabrial, Alexandria, Egypt",
        "Gabrial Station, Alexandria, Egypt"
    ],
    "Victoria": [
        "Victoria, Alexandria, Egypt",
        "Victoria Station, Alexandria, Egypt",
        "Victoria Square, Alexandria, Egypt"
    ],
    "Mohamed Naguib": ["Mohamed Naguib, Alexandria, Egypt"],
    "Sidi Bishr": ["Sidi Bishr, Alexandria, Egypt"],
    "Miami": ["Miami, Alexandria, Egypt"],
    "El Asafra": [
        "El Asafra, Alexandria, Egypt",
        "Al Asafra, Alexandria, Egypt"
    ],
    "El Mandara": ["El Mandara, Alexandria, Egypt"],
    "Montaza": ["Montaza, Alexandria, Egypt"],
    "El Islah": [
        "El Islah, Alexandria, Egypt",
        "Al Islah, Alexandria, Egypt",
        "Islah, Alexandria, Egypt"
    ],
    "El Maamoura": ["El Maamoura, Alexandria, Egypt"],
    "Toson": ["Toson, Alexandria, Egypt"],
    "Abu Qir": ["Abu Qir, Alexandria, Egypt"]
}

# تحميل النتائج القديمة للحفاظ على الإحداثيات اللي اتحددت
file_name = "stations_coordinates.json"

if os.path.exists(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        old_results = json.load(file)
else:
    old_results = {}

results = {}

# تحويل النتائج القديمة للأسماء الموحدة
for station, queries in stations.items():
    for query in queries:
        if query in old_results:
            results[station] = old_results[query]
            break

geolocator = Nominatim(
    user_agent="alexandria_smart_navigator_ai201"
)

print("Starting coordinate search...\n")

for station, queries in stations.items():

    if station in results:
        print(f"Already found: {station}")
        continue

    found = False

    for query in queries:
        print("Searching:", query)

        try:
            location = geolocator.geocode(query, timeout=15)

            if location:
                results[station] = {
                    "latitude": location.latitude,
                    "longitude": location.longitude,
                    "matched_address": location.address
                }

                print("Found:", location.latitude, location.longitude)
                found = True
                break

            else:
                print("Not found. Trying another name...")

        except Exception as error:
            print("Error:", error)

        time.sleep(1.2)

    if not found:
        print("Could not find:", station)

# حفظ النتائج
with open(file_name, "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)

print("\n========== RESULTS ==========")
print("Successfully found:", len(results), "out of", len(stations))

missing = [name for name in stations if name not in results]

if missing:
    print("\nStill missing:")
    for name in missing:
        print("-", name)
else:
    print("\nAll stations coordinates found!")

print("\nSaved to:", file_name)
