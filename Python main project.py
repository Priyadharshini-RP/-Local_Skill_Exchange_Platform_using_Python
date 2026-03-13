users = []
print("Welcome to the Local Skill Exchange Platform")
def register_user():
    name = input("Enter your name: ")
    teach = input("Enter skill you can teach: ")
    learn = input("Enter skill you want to learn: ")
    users.append([name, teach, learn])
    print("User registered successfully")
def count_users(n):   # Recursive function
    if n == 0:
        return 0
    else:
        return 1 + count_users(n-1)
def view_users():
    if len(users) == 0:
        print("No users registered\n")
    else:
        print("\nRegistered Users:")
        for u in users:
            print("Name:", u[0], "| Teach:", u[1], "| Learn:", u[2])
        total = count_users(len(users))   # recursion call
        print("Total users registered:", total)
        print()
def find_match():
    skill = input("Enter skill you want to learn: ")
    found = False
    print("\nPeople who can teach this skill:")
    for u in users:
        if u[1].lower() == skill.lower():
            print(u[0], "can teach", skill)
            found = True
    if not found:
        print("No match found")
    print()
while True:
    print("Local Skill Exchange Platform")
    print("1. Register User")
    print("2. View Users")
    print("3. Find Skill Match")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        register_user()
    elif choice == "2":
        view_users()
    elif choice == "3":
        find_match()
    elif choice == "4":
        print("Thank you for using the platform")
        break
    else:
        print("Invalid choice")
