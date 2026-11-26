"""Estimate monthly emissions from household electricity and road fuel."""

from dataclasses import dataclass
from math import isfinite


# Energy Commission 2024 provisional grid factors, in kg CO2e/kWh.
GRID_REGIONS = {
    "1": ("Peninsular Malaysia", 0.740),
    "2": ("Sabah", 0.539),
    "3": ("Sarawak", 0.199),
}
LITRES_PER_US_GALLON = 3.785411784
PETROL_FACTOR = 8.887 / LITRES_PER_US_GALLON
DIESEL_FACTOR = 10.180 / LITRES_PER_US_GALLON
MAX_AMOUNT = 1_000_000


@dataclass(frozen=True)
class MonthlyActivity:
    """Activity and allocation assumptions for one month."""

    region: str
    grid_factor: float
    household_kwh: float
    residents: int
    petrol_litres: float
    diesel_litres: float


@dataclass(frozen=True)
class Footprint:
    """Estimated emissions by category in kg CO2e."""

    electricity: float
    petrol: float
    diesel: float

    @property
    def total(self):
        return self.electricity + self.petrol + self.diesel


def display_menu():
    print("\n=== Personal Carbon Footprint Calculator ===")
    print("SDG 13 | Climate Action | Malaysia")
    print("1. Enter monthly activity and calculate")
    print("2. View latest estimate")
    print("3. View factors and scope")
    print("4. Exit")


def read_amount(prompt):
    while True:
        try:
            amount = float(input(prompt).strip())
        except ValueError:
            print("Enter a number, such as 0 or 25.5.")
            continue
        if isfinite(amount) and 0 <= amount <= MAX_AMOUNT:
            return amount
        print("Enter a finite amount from 0 to 1,000,000.")


def read_residents():
    while True:
        try:
            residents = int(input("Household residents, including you (1-1000): "))
        except ValueError:
            residents = 0
        if 1 <= residents <= 1000:
            return residents
        print("Enter a whole number from 1 to 1000.")


def select_region():
    print("\nSelect your electricity grid.")
    for choice, (name, _) in GRID_REGIONS.items():
        print(f"{choice}. {name}")
    while True:
        choice = input("Grid (1-3): ").strip()
        if choice in GRID_REGIONS:
            return GRID_REGIONS[choice]
        print("Choose 1, 2, or 3.")


def enter_activity():
    print("\nUse figures from the same month. Enter 0 for any unused fuel.")
    region, grid_factor = select_region()
    kwh = read_amount("Household electricity (kWh): ")
    residents = read_residents()
    petrol = read_amount("Your share of petrol used (litres): ")
    diesel = read_amount("Your share of diesel used (litres): ")
    return MonthlyActivity(region, grid_factor, kwh, residents, petrol, diesel)


def calculate_footprint(activity):
    # Allocate electricity equally, then apply one factor to each activity.
    personal_kwh = activity.household_kwh / activity.residents
    return Footprint(
        personal_kwh * activity.grid_factor,
        activity.petrol_litres * PETROL_FACTOR,
        activity.diesel_litres * DIESEL_FACTOR,
    )


def recommend_action(result):
    transport = result.petrol + result.diesel
    if result.total == 0:
        return "No emissions were estimated from the activities entered."
    elif result.electricity > transport:
        return "Electricity contributes most. Start by reducing unnecessary AC use."
    elif transport > result.electricity:
        return "Road fuel contributes most. Try combining trips or using public transport."
    else:
        return "Both categories contribute equally. Try using less electricity and fuel."


def display_results(activity, result):
    print(f"\n--- Monthly estimate | {activity.region} ---")
    print("Category                       kg CO2e")
    print(f"Electricity (your share)  {result.electricity:12,.2f}")
    print(f"Petrol                    {result.petrol:12,.2f}")
    print(f"Diesel                    {result.diesel:12,.2f}")
    print(f"Total                     {result.total:12,.2f}")
    print(recommend_action(result))
    print("Scope: household grid electricity and road fuel only.")


def display_factors():
    print("\n--- Emission factors ---")
    for name, factor in GRID_REGIONS.values():
        print(f"{name}: {factor:.3f} kg CO2e/kWh")
    print("Electricity source: Malaysia Energy Commission, 2024 provisional.")
    print(f"Petrol: {PETROL_FACTOR:.5f} kg CO2/litre")
    print(f"Diesel: {DIESEL_FACTOR:.5f} kg CO2/litre")
    print("Fuel source: US EPA tailpipe CO2 factors, converted to litres.")
    print("Scope excludes food, flights, other purchases and upstream fuel emissions.")
    print("Only the latest estimate is held during the current session.")


def exit_application():
    print("Thank you for using the calculator.")


def main():
    latest_estimate = None
    try:
        while True:
            display_menu()
            choice = input("Choose an option (1-4): ").strip()
            if choice == "1":
                activity = enter_activity()
                result = calculate_footprint(activity)
                latest_estimate = (activity, result)
                display_results(activity, result)
            elif choice == "2":
                if latest_estimate is None:
                    print("No estimate yet. Choose option 1 to calculate.")
                else:
                    display_results(*latest_estimate)
            elif choice == "3":
                display_factors()
            elif choice == "4":
                break
            else:
                print("Invalid option. Choose 1, 2, 3, or 4.")
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Closing the calculator.")
    exit_application()


if __name__ == "__main__":
    main()
