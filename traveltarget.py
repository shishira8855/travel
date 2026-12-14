# Event 4: Code the Shift | SDG 13 - Climate Action
# Problem 2: Stay Within a Travel Emissions Target

# Sample emission factors (g CO2e per passenger-km)
# Replace with the organisers' exact sample factors if provided
EMISSION_FACTORS = {
    "car": 170.0,
    "bus": 65.0,
    "metro": 30.0,
}


def get_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a whole number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")


def get_valid_mode(prompt: str) -> str:
    while True:
        mode = input(prompt).strip().lower()
        if mode in EMISSION_FACTORS:
            return mode
        print(f"Invalid mode. Choose from: {', '.join(EMISSION_FACTORS.keys())}")


def calculate_total(legs: list[dict], group_size: int = 1) -> float:
    per_person = sum(
        leg["distance"] * EMISSION_FACTORS[leg["mode"].lower()]
        for leg in legs
    )
    return per_person * group_size


def evaluate_trip(target: float, legs: list[dict], group_size: int = 1) -> None:
    original_total = calculate_total(legs, group_size)

    print("\n=== Planned Trip Summary ===")
    print(f"Group Size: {group_size} student(s)")
    for i, leg in enumerate(legs, start=1):
        mode = leg["mode"].lower()
        dist = leg["distance"]
        leg_co2 = dist * EMISSION_FACTORS[mode] * group_size
        print(f"Leg {i}: {dist} km by {mode.capitalize()} -> {leg_co2:.2f} g CO2e")

    print(f"\nTarget Limit   : {target:.2f} g CO2e")
    print(f"Total Emissions: {original_total:.2f} g CO2e")

    if original_total <= target:
        print("Result: Within target! No changes needed.")
        return

    print(f"Result: Exceeds target by {original_total - target:.2f} g CO2e")

    # Find the leg contributing the highest emissions
    worst_idx = max(
        range(len(legs)),
        key=lambda i: legs[i]["distance"] * EMISSION_FACTORS[legs[i]["mode"].lower()],
    )
    worst_leg = legs[worst_idx]
    old_mode = worst_leg["mode"].lower()

    # Test switching that leg to cleaner modes (ordered from higher to lower factor)
    cleaner_modes = sorted(
        EMISSION_FACTORS.keys(),
        key=lambda m: EMISSION_FACTORS[m],
        reverse=True,
    )

    best_change = None
    for new_mode in cleaner_modes:
        if EMISSION_FACTORS[new_mode] >= EMISSION_FACTORS[old_mode]:
            continue

        updated_legs = [dict(item) for item in legs]
        updated_legs[worst_idx]["mode"] = new_mode
        new_total = calculate_total(updated_legs, group_size)

        best_change = (worst_idx + 1, worst_leg["distance"], old_mode, new_mode, new_total)
        if new_total <= target:
            break

    if best_change:
        leg_num, dist, old_m, new_m, revised_total = best_change
        saved = original_total - revised_total
        print("\n=== Suggested Single Change ===")
        print(f"Change Leg {leg_num} ({dist} km) from {old_m.capitalize()} to {new_m.capitalize()}")
        print(f"Revised Emissions: {revised_total:.2f} g CO2e (Saves {saved:.2f} g CO2e)")
        if revised_total <= target:
            print("Status: Now WITHIN target!")
        else:
            print("Status: Emissions reduced, though additional leg adjustments may be needed.")


def run_custom_input() -> None:
    target = get_positive_float("\nEnter emissions target (g CO2e): ")
    group_size = get_positive_int("Enter number of students in group: ")
    num_legs = get_positive_int("How many travel legs? ")
    legs = []

    for i in range(1, num_legs + 1):
        print(f"\n--- Leg {i} ---")
        mode = get_valid_mode("Enter mode (car / bus / metro): ")
        distance = get_positive_float("Enter distance in km: ")
        legs.append({"mode": mode, "distance": distance})

    evaluate_trip(target, legs, group_size)


if __name__ == "__main__":
    print("Event 4: Code the Shift | SDG 13 - Climate Action")
    print("Problem 2: Stay Within a Travel Emissions Target")
    print("1. Run Sample Demo (6 km Car + 8 km Metro, Target = 1000 g CO2e)")
    print("2. Enter Your Own Target & Travel Legs")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "2":
        run_custom_input()
    else:
        demo_target = 1000.0
        demo_legs = [
            {"mode": "car", "distance": 6.0},
            {"mode": "metro", "distance": 8.0},
        ]
        evaluate_trip(demo_target, demo_legs, group_size=1)