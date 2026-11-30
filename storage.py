import csv
import os
FILE_NAME = "workouts.csv"
FIELDNAMES = ["date", "exercise", "duration", "calories"]
def save_workout(workout):
    """Save workout details into a CSV file."""
    file_exists = os.path.exists(FILE_NAME)
    try:
        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=FIELDNAMES
            )
            if not file_exists:
                writer.writeheader()
            writer.writerow(workout)
        print("Workout saved successfully!")
        return True
    except (OSError, csv.Error) as error:
        print(f"Error saving workout: {error}")
        return False
def show_workouts():
    """Display saved workouts in a readable format."""
    if not os.path.exists(FILE_NAME):
        print("No workout records found.")
        return
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            workouts = list(reader)
            if not workouts:
                print("No workout records found.")
                return
            print("\n========== WORKOUT HISTORY ==========")
            print(
                f"{'Date':<15}"
                f"{'Exercise':<20}"
                f"{'Duration':<15}"
                f"{'Calories':<10}"
            )
            print("-" * 60)
            for workout in workouts:
                print(
                    f"{workout['date']:<15}"
                    f"{workout['exercise']:<20}"
                    f"{workout['duration']:<15}"
                    f"{workout['calories']:<10}"
                )
            print("=" * 60)
    except (OSError, csv.Error) as error:
        print(f"Error reading workout records: {error}")