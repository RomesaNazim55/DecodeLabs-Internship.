import random
import string


def generate_password(length):
    """
    Generate a random password containing
    uppercase letters, lowercase letters, and numbers.
    """
    characters = string.ascii_letters + string.digits

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


def main():
    """Run the Random Password Generator."""
    print("======================================")
    print("       RANDOM PASSWORD GENERATOR")
    print("======================================")

    while True:
        user_input = input(
            "\nEnter password length (minimum 4): "
        ).strip()

        try:
            length = int(user_input)

            if length < 4:
                print("Password length must be at least 4.")
                continue

            password = generate_password(length)

            print("\n---------- GENERATED PASSWORD ----------")
            print(password)
            print("-----------------------------------------")
            print(f"Password Length: {length} characters")

            break

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print("\nPassword generated successfully.")


if __name__ == "__main__":
    main()