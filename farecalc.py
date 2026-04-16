RATES = {
    'Economy': 10,
    'Premium': 18,
    'SUV':     25
}

SURGE_START = 17
SURGE_END   = 20
SURGE_MULT  = 1.5


def calculate_fare(km, vehicle_type, hour):
    if vehicle_type not in RATES:
        return None

    base_fare   = km * RATES[vehicle_type]
    surge_active = SURGE_START <= hour <= SURGE_END
    final_fare  = base_fare * SURGE_MULT if surge_active else base_fare

    return {
        'base_fare':    base_fare,
        'surge_active': surge_active,
        'final_fare':   final_fare
    }


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("  Value must be greater than zero. Try again.")
                continue
            return value
        except ValueError:
            print("  Please enter a valid number.")


def get_hour():
    while True:
        try:
            hour = int(input("Enter the hour of travel (0-23): "))
            if 0 <= hour <= 23:
                return hour
            print("  Hour must be between 0 and 23.")
        except ValueError:
            print("  Please enter a whole number.")


def main():
    print("=" * 40)
    print("       CityCab  -  FareCalc v1.0       ")
    print("=" * 40)

    km           = get_positive_float("Enter distance in km: ")
    hour         = get_hour()

    print("\nAvailable vehicles:", ", ".join(RATES.keys()))
    vehicle_type = input("Choose vehicle type: ").strip().title()

    result = calculate_fare(km, vehicle_type, hour)

    if result is None:
        print(f"\n  Service Not Available: '{vehicle_type}' is not offered.")
        print("  Please choose from:", ", ".join(RATES.keys()))
        return

    print("\n" + "=" * 40)
    print("           PRICE  RECEIPT               ")
    print("=" * 40)
    print(f"  Vehicle      : {vehicle_type}")
    print(f"  Distance     : {km:.1f} km")
    print(f"  Rate/km      : Rs {RATES[vehicle_type]}")
    print(f"  Base Fare    : Rs {result['base_fare']:.2f}")

    if result['surge_active']:
        print(f"  Surge (1.5x) : Applied  [{SURGE_START}:00 - {SURGE_END}:00]")
    else:
        print("  Surge        : Not applied")

    print("-" * 40)
    print(f"  TOTAL FARE   : Rs {result['final_fare']:.2f}")
    print("=" * 40)
    print("  Thank you for riding with CityCab!")


if __name__ == "__main__":
    main()
