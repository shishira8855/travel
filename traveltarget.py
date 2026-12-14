# Event 4: Code the Shift
# Problem: Stay Within a Travel Emissions Target
# SDG 13 - Climate Action

factors = {
    "car": 0.192,
    "bus": 0.105,
    "metro": 0.041
}

target = float(input("Enter emissions target (kg CO2e): "))
n = int(input("Enter number of travel legs: "))

legs = []
total = 0

for i in range(n):
    print(f"\nTravel Leg {i + 1}")

    distance = float(input("Enter distance (km): "))
    mode = input("Enter mode (car/bus/metro): ").lower()

    if distance <= 0 or mode not in factors:
        print("Invalid input. Please enter valid data.")
        raise SystemExit

    emissions = distance * factors[mode]

    legs.append({
        "distance": distance,
        "mode": mode,
        "emissions": emissions
    })

    total += emissions

print("\n----- TRAVEL EMISSIONS REPORT -----")
print(f"Total emissions: {total:.3f} kg CO2e")
print(f"Target emissions: {target:.3f} kg CO2e")

if total <= target:
    print("Status: Within the emissions target!")
    print("Great! Your travel plan supports climate action.")

else:
    print("Status: Target exceeded!")

    best_saving = 0
    best_change = None

    # Find the single change that saves the most emissions
    for i, leg in enumerate(legs):
        current_factor = factors[leg["mode"]]

        for new_mode, new_factor in factors.items():
            if new_factor < current_factor:
                saving = leg["distance"] * (
                    current_factor - new_factor
                )

                if saving > best_saving:
                    best_saving = saving
                    best_change = (i, new_mode)

    if best_change is not None:
        index, new_mode = best_change

        revised_total = total - best_saving

        print("\n----- SUGGESTED IMPROVEMENT -----")
        print(f"Replace Leg {index + 1}: "
              f"{legs[index]['mode'].upper()} "
              f"with {new_mode.upper()}")

        print(f"Original emissions: {total:.3f} kg CO2e")
        print(f"Revised emissions: {revised_total:.3f} kg CO2e")
        print(f"Emissions saved: {best_saving:.3f} kg CO2e")

        if revised_total <= target:
            print("New plan is within the target!")
        else:
            print("The new plan is better, but still exceeds the target.")

    else:
        print("No lower-emission alternative is available.")
