# Suraj Singh
# 0103CS231424


import os
import random
import datetime


QUIZ_FILES = "quiz.txt"

def load_users():
    users = {}
    if os.path.exists("users.txt"):
        with open("users.txt") as f:
            for line in f:
                parts = line.strip().split('|')
                if len(parts) == 7:
                    uname, pwd, email, branch, year, contact, name = parts
                    users[uname] = {'pwd': pwd, 'email': email, 'branch': branch, 'year': year, 'contact': contact, 'name': name}
    return users

def save_users(users):
    with open("users.txt", 'w') as f:
        for uname, data in users.items():
            line = '|'.join([uname, data['pwd'], data['email'], data['branch'], data['year'], data['contact'], data['name']])
            f.write(line + '\n')

def register(users):
    print("User Registration")
    uname = input("Username: ")
    if uname in users:
        print("Username exists.")
        return
    pwd = input("Password: ")
    email = input("Email: ")
    branch = input("Branch: ")
    year = input("Year: ")
    contact = input("Contact: ")
    name = input("Name: ")
    users[uname] = {'pwd': pwd, 'email': email, 'branch': branch, 'year': year, 'contact': contact, 'name': name}
    save_users(users)
    print("Registration Successful.\n")

def login(users):
    print("Login")
    uname = input("Username: ")
    pwd = input("Password: ")
    if uname == 'admin' and pwd == 'admin123':
        return 'admin', None
    if uname in users and users[uname]['pwd'] == pwd:
        return 'user', uname
    print("Login Failed.")
    return None, None

def load_questions():
    questions = []
    fname = QUIZ_FILES
    if fname and os.path.exists(fname):
        with open(fname) as f:
            for line in f:
                q = line.strip().split('|')
                if len(q) == 6:
                    question, opt1, opt2, opt3, opt4, ans = q
                    questions.append({'q': question, 'opts': [opt1, opt2, opt3, opt4], 'ans': ans})
    return questions

def attempt_quiz(uname):
    questions = load_questions()
    if not questions:
        print("No questions found.")
        return
    score = 0
    total = min(10, len(questions))
    quiz_questions = random.sample(questions, total)
    for i, q in enumerate(quiz_questions, 1):
        print(f"Q{i}: {q['q']}")
        for idx, opt in enumerate(q['opts'], 1):
            print(f"{idx}. {opt}")
        ans = input("Your answer (1-4): ")
        if ans.isdigit() and int(ans)-1 < 4 and q['opts'][int(ans)-1] == q['ans']:
            score += 1
    print(f"Quiz Over! Score: {score}/{total}")
    dt = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    with open("scores.txt", 'a') as f:
        f.write(f"{uname}|quiz|{score}/{total}|{dt}\n")

def show_scores(uname):
    if os.path.exists("scores.txt"):
        with open("scores.txt") as f:
            print("\nYour Score History:")
            for line in f:
                parts = line.strip().split('|')
                if len(parts) == 4 and parts[0] == uname:
                    _, cat, marks, dt = parts
                    print(f"{cat:8} {marks:10} {dt}")

def update_profile(users, uname):
    print("Update Profile Fields (leave blank to keep current):")
    for field in ['email', 'branch', 'year', 'contact', 'name']:
        old = users[uname][field]
        val = input(f"{field} [{old}]: ").strip()
        if val: users[uname][field] = val
    save_users(users)
    print("Profile Updated.\n")

def show_profile(users, uname):
    print("\nProfile Information:")
    for k, v in users[uname].items():
        print(f"{k.capitalize()}: {v}")

def main():
    users = load_users()
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        ch = input("Select: ")
        if ch == '1':
            register(users)
        elif ch == '2':
            role, uname = login(users)
            if role == 'user':
                while True:
                    print("\n1. Attempt Quiz\n2. Score\n3. Update Profile\n4. Profile\n5. Logout")
                    ch2 = input("Choose: ")
                    if ch2 == '1':
                        attempt_quiz(uname)
                    elif ch2 == '2':
                        show_scores(uname)
                    elif ch2 == '3':
                        update_profile(users, uname)
                    elif ch2 == '4':
                        show_profile(users, uname)
                    elif ch2 == '5':
                        break
            elif role == 'admin':
                print("Admin Login Successful.")
            else:
                continue
        elif ch == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid.")

if _name_ == "_main_":
    main()