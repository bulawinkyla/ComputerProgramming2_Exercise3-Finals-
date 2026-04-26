def save_user():
    try:
        name = input("Enter name: ").strip()
        
        if not name:
            raise ValueError("Name cannot be empty.")
        
        age = int(input("Enter age: "))
        
        if age <= 0:
            raise ValueError("Age must be positive.")

        with open("users.txt", "a") as file:
            file.write(f"{name} - {age}\n")

        print("User saved!")

    except ValueError as e:
        print("Error:", e)

    finally:
        print("System complete.")


def display_users():
    try:
        with open("users.txt", "r") as file:
            print("\nSaved Users:")
            print(file.read())

    except FileNotFoundError:
        print("No users yet.")

    finally:
        print("System complete.")


save_user()
display_users()
