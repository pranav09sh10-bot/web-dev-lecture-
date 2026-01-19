"""
Calorie Meter — corrected formula
Formula: kcal_per_min = 0.0175 * MET * weight_kg
Total kcal = kcal_per_min * duration_minutes
Reference: standard MET to kcal conversion
"""

ACTIVITIES = {
    "sleeping": 0.9,
    "sitting": 1.3,
    "standing": 1.8,
    "walking_slow (3 km/h)": 2.5,
    "walking_brisk (5 km/h)": 3.5,
    "jogging (8 km/h)": 7.0,
    "running (10 km/h)": 10.0,
    "cycling_moderate": 6.8,
    "swimming_moderate": 6.0,
    "weight_training": 6.0,
    "yoga": 3.0,
    "typing": 1.8,
}

def lbs_to_kg(lbs: float) -> float:
    return lbs * 0.45359237

def calories_burned(met: float, weight_kg: float, duration_minutes: float) -> float:
    """
    Correct MET -> kcal formula:
      kcal_per_min = 0.0175 * MET * weight_kg
      total_kcal = kcal_per_min * duration_minutes
    """
    kcal_per_min = 0.0175 * met * weight_kg
    return kcal_per_min * duration_minutes

def choose_activity():
    print("\nChoose an activity:")
    keys = list(ACTIVITIES.keys())
    for i, name in enumerate(keys, start=1):
        print(f" {i}. {name} (MET={ACTIVITIES[name]})")
    print(f" {len(keys)+1}. custom (enter your own MET)")

    choice = input("Enter number or MET or name: ").strip()
    try:
        idx = int(choice)
        if 1 <= idx <= len(keys):
            return ACTIVITIES[keys[idx-1]], keys[idx-1]
        elif idx == len(keys) + 1:
            met = float(input("Enter custom MET (e.g. 4.5): ").strip())
            return met, "custom"
    except Exception:
        if choice.lower() in ACTIVITIES:
            return ACTIVITIES[choice.lower()], choice.lower()
        try:
            met = float(choice)
            return met, "custom"
        except Exception:
            pass

    print("Invalid choice. Defaulting to 'walking_brisk (5 km/h)'.")
    return ACTIVITIES["walking_brisk (5 km/h)"], "walking_brisk (5 km/h)"

def main():
    print("=== Calorie Meter (corrected) ===")
    w_unit = input("Enter weight units: kg or lbs (default kg): ").strip().lower()
    raw_weight = input("Enter your weight (number): ").strip()
    try:
        weight = float(raw_weight)
    except:
        print("Invalid weight; using 70 kg as default.")
        weight = 70.0
        w_unit = "kg"

    if w_unit.startswith("lb") or w_unit == "lbs" or w_unit == "pounds":
        weight_kg = lbs_to_kg(weight)
    else:
        weight_kg = weight

    met, activity_name = choose_activity()

    raw_dur = input("Enter duration in minutes (e.g. 30): ").strip()
    try:
        duration_min = float(raw_dur)
        if duration_min <= 0:
            raise ValueError()
    except:
        print("Invalid duration; using 30 minutes.")
        duration_min = 30.0

    kcal = calories_burned(met, weight_kg, duration_min)
    per_min = kcal / duration_min

    print("\n--- Results ---")
    print(f"Activity: {activity_name} (MET = {met})")
    print(f"Weight: {weight_kg:.2f} kg")
    print(f"Duration: {duration_min:.1f} minutes")
    print(f"Estimated calories burned: {kcal:.1f} kcal ({per_min:.2f} kcal/min)")

if __name__ == "__main__":
    main()
