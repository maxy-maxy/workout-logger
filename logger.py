import datetime

sessions = []
next_session_id = 1


def read_int(prompt, min_value=0):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            value = int(value)
            if value >= min_value:
                return value
        print("Please enter a valid number.")


def find_by_id(items, item_id):
    return next((item for item in items if item["id"] == item_id), None)


def create_session():
    global next_session_id
    name = input("Session name: ").strip()
    if not name:
        print("Session name is required.")
        return
    date_text = input("Date (YYYY-MM-DD) [today]: ").strip() or datetime.date.today().isoformat()
    try:
        datetime.datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return
    sessions.append({
        "id": next_session_id,
        "name": name,
        "date": date_text,
        "exercises": [],
        "next_exercise_id": 1,
    })
    print(f"Created session [{next_session_id}] {name} on {date_text}.")
    next_session_id += 1


def list_sessions():
    if not sessions:
        print("No workout sessions found.")
        return
    for session in sessions:
        print(f"[{session['id']}] {session['name']} ({session['date']}) - {len(session['exercises'])} exercise(s)")


def add_exercise():
    if not sessions:
        print("Create a workout session first.")
        return
    session = find_by_id(sessions, read_int("Session ID: ", 1))
    if not session:
        print("Session not found.")
        return
    name = input("Exercise name: ").strip()
    if not name:
        print("Exercise name is required.")
        return
    exercise = {
        "id": session["next_exercise_id"],
        "name": name,
        "sets": read_int("Sets: ", 1),
        "reps": read_int("Reps per set: ", 1),
        "weight": read_int("Weight (kgs): ", 0),
    }
    session["exercises"].append(exercise)
    session["next_exercise_id"] += 1
    print(f"Added exercise [{exercise['id']}] {name} to session [{session['id']}].")


def view_exercises():
    if not sessions:
        print("No sessions available.")
        return
    session = find_by_id(sessions, read_int("Session ID: ", 1))
    if not session:
        print("Session not found.")
        return
    if not session["exercises"]:
        print("No exercises in this session.")
        return
    for exercise in session["exercises"]:
        print(f"[{exercise['id']}] {exercise['name']} - {exercise['sets']}x{exercise['reps']} @ {exercise['weight']} lbs")

def delete_exercise():
    if not sessions:
        print("No sessions available.")
        return
    session = find_by_id(sessions, read_int("Session ID: ", 1))
    if not session:
        print("Session not found.")
        return
    exercise = find_by_id(session["exercises"], read_int("Exercise ID: ", 1))
    if not exercise:
        print("Exercise not found.")
        return
    session["exercises"].remove(exercise)
    print(f"Deleted exercise [{exercise['id']}] from session [{session['id']}].")

def main():
    while True:
        print("\nWorkout Logger")
        print("1. Create session")
        print("2. Add exercise to session")
        print("3. List sessions")
        print("4. View exercises in session")
        print("5. Update exercise")
        print("6. Delete exercise")
        print("7. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            create_session()
        elif choice == "2":
            add_exercise()
        elif choice == "3":
            list_sessions()
        elif choice == "4":
            view_exercises()
        elif choice == "5":
            update_exercise()
        elif choice == "6":
            delete_exercise()
        elif choice == "7":
            delete_session()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option.")


if __name__ == "__main__":
    main()
