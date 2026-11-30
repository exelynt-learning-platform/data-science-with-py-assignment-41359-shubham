from workout import add_workout
from storage import save_workout, show_workouts
def main():
    while True:
        print("\n===== WORKOUT LOG =====")
        print("1. Add Workout")
        print("2. View Workouts")
        print("3. Exit")
        try:
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                workout = add_workout()
                save_workout(workout)
            elif choice == "2":
                show_workouts()
            elif choice == "3":
                print("Thank you for using Workout Log!")
                break
            else:
                print("Invalid choice. Please try again.")
        except KeyboardInterrupt:
            print("\nProgram interrupted. Exiting safely.")
            break
        except EOFError:
            print("\nInput ended. Exiting safely.")
            break
if __name__ == "__main__":
    main()