
import os
import random
import string
import getpass   # for hidden password entry (works in terminal)

USERS_FILE = "users.txt"
QUIZ_SCORES_FILE = "quiz_scores.txt"

# ---------------------------
# Utility functions
# ---------------------------
def ensure_files_exist():
    """Create necessary files if they don't exist."""
    for f in (USERS_FILE, QUIZ_SCORES_FILE):
        if not os.path.exists(f):
            open(f, "w").close()

def clear_screen():
    """Attempt to clear the terminal screen (works on most terminals)."""
    os.system('cls' if os.name == 'nt' else 'clear')

# ---------------------------
# Authentication
# ---------------------------
def register():
    ensure_files_exist()
    print("\n--- Register ---")
    username = input("Choose a username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return
    # Check duplicate
    with open(USERS_FILE, "r") as f:
        for line in f:
            if line.strip().split(",")[0] == username:
                print("Username already exists. Try logging in or pick another username.")
                return
    # Use getpass so password isn't shown on screen
    password = getpass.getpass("Choose a password: ").strip()
    if not password:
        print("Password cannot be empty.")
        return
    with open(USERS_FILE, "a") as f:
        f.write(f"{username},{password}\n")
    print("Registration successful! You can now login.\n")

def login():
    ensure_files_exist()
    print("\n--- Login ---")
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ").strip()
    with open(USERS_FILE, "r") as f:
        users = [line.strip().split(",") for line in f if line.strip()]
    for u, p in users:
        if u == username and p == password:
            print(f"Welcome back, {username}!\n")
            return username
    print("Login failed. Check username/password.\n")
    return None

# ---------------------------
# Grade Calculator
# ---------------------------
def grade_calculator(username):
    try:
        subjects = int(input("How many subjects? "))
        if subjects <= 0:
            print("Enter a positive number.")
            return
    except ValueError:
        print("Please enter a valid integer.")
        return

    total = 0.0
    marks_list = []
    for i in range(subjects):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i+1} (0-100): "))
                if 0 <= mark <= 100:
                    marks_list.append(mark)
                    total += mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a numeric value (e.g., 72.5).")

    average = total / subjects
    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"\nAverage: {average:.2f}")
    print(f"Grade: {grade}\n")

    # Save to a user-specific grades file
    filename = f"grades_{username}.txt"
    with open(filename, "a") as f:
        f.write(f"Subjects:{subjects} Marks:{','.join(map(str, marks_list))} Average:{average:.2f} Grade:{grade}\n")
    print(f"Saved results to {filename}\n")

# ---------------------------
# Quiz Game
# ---------------------------
DEFAULT_QUESTIONS = {
    "What is the capital of India?": "Delhi",
    "What is 5 + 7?": "12",
    "Python is a ___ language.": "programming",
    "What color is the sky on a clear day?": "blue",
    "Who wrote the Harry Potter series?": "Rowling",
    "What does CPU stand for?": "central processing unit",
    "What is 10 * 8?": "80",
    "Which planet is known as the Red Planet?": "Mars",
    "What is the boiling point of water in Celsius?": "100",
    "Which language is primarily used for web pages?": "html"
}

def quiz_game(username, questions=DEFAULT_QUESTIONS, num_questions=3):
    print("\n--- Quiz Game ---")
    if num_questions > len(questions):
        num_questions = len(questions)
    chosen = random.sample(list(questions.items()), num_questions)
    score = 0
    for q, ans in chosen:
        response = input(q + " ").strip()
        if response.lower() == ans.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The answer is: {ans}")
    print(f"\nYour score: {score}/{num_questions}\n")

    # Save score
    with open(QUIZ_SCORES_FILE, "a") as f:
        f.write(f"{username},{score},{num_questions}\n")
    print(f"Saved quiz score to {QUIZ_SCORES_FILE}\n")

# ---------------------------
# Password Generator
# ---------------------------
def password_generator():
    try:
        length = int(input("Enter desired password length (e.g., 8): "))
        if length <= 0:
            print("Length must be positive.")
            return
    except ValueError:
        print("Please enter an integer.")
        return

    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    print(f"Generated password: {password}\n")

# ---------------------------
# View saved data helpers
# ---------------------------
def view_my_grades(username):
    filename = f"grades_{username}.txt"
    if not os.path.exists(filename):
        print("No saved grades yet.\n")
        return
    print(f"\n--- Saved grades for {username} ---")
    with open(filename, "r") as f:
        for line in f:
            print(line.strip())
    print()

def view_quiz_leaderboard(top_n=10):
    if not os.path.exists(QUIZ_SCORES_FILE):
        print("No quiz data yet.\n")
        return
    scores = []
    with open(QUIZ_SCORES_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                u, s, total = parts
                try:
                    score_frac = int(s) / int(total)
                except:
                    score_frac = 0
                scores.append((u, int(s), int(total), score_frac))
    scores.sort(key=lambda x: (-x[3], -x[1]))  # best percentage first, then raw score
    print("\n--- Quiz Leaderboard ---")
    for i, (u, s, total, pct) in enumerate(scores[:top_n], 1):
        print(f"{i}. {u} — {s}/{total} ({pct*100:.1f}%)")
    print()

# ---------------------------
# Main menu and program flow
# ---------------------------
def main_menu(username):
    while True:
        print("Smart Student Dashboard — Main Menu")
        print("1. Grade Calculator")
        print("2. Take Quiz")
        print("3. Generate Password")
        print("4. View My Saved Grades")
        print("5. View Quiz Leaderboard")
        print("6. Logout")
        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            grade_calculator(username)
        elif choice == "2":
            quiz_game(username)
        elif choice == "3":
            password_generator()
        elif choice == "4":
            view_my_grades(username)
        elif choice == "5":
            view_quiz_leaderboard()
        elif choice == "6":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice. Try again.\n")

def start_program():
    ensure_files_exist()
    clear_screen()
    print("Welcome to Smart Student Dashboard")
    while True:
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user:
                main_menu(user)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    start_program()
