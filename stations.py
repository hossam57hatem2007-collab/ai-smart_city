
ABU_QIR_STATIONS = [
    " mhatet Misr",
    "Bab Sharq",
    "El Hadra",
    "Sporting",
    "Sidi Gaber",
    "Kafr Abdou",
    "El dahiria",
    "El Souqh",
    "Ghebrial",
    "Victoria",
    "Mohamed Naguib",
    "Sidi Bishr",
    "Miami",
    "El Asafra",
    "El Mandara",
    "El Montazah",
    "El Islah",
    "El Maamoura",
    "Toson",
    "Abu Qir"
]

if __name__ == "__main__":
    for i, station in enumerate(ABU_QIR_STATIONS, 1):
        print(f"{i}. {station}")

    print("Total stations:", len(ABU_QIR_STATIONS))
