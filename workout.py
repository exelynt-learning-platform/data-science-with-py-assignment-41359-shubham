from datetime import datetime
def get_positive_integer(message):
    """Accept only positive integer values."""
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def get_non_negative_integer(message):
    """Accept zero or positive integer values."""
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Value cannot be negative.")
            else:
                return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def add_workout():
    exercise = input("Enter exercise name: ").strip()
    while not exercise:
        print("Exercise name cannot be empty.")
        exercise = input("Enter exercise name: ").strip()
    duration = get_positive_integer(
        "Enter duration in minutes: "
    )
    calories = get_non_negative_integer(
        "Enter calories burned: "
    )
    workout = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "exercise": exercise,
        "duration": duration,
        "calories": calories
    }
    return workout