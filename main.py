
import re
import getpass
import secrets
import string

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"


def banner():
    print(CYAN + r"""
  ____                 ____                     _
 |  _ \ __ _ ___ ___  / ___|_   _  __ _ _ __ __| |
 | |_) / _` / __/ __|| |  _| | | |/ _` | '__/ _` |
 |  __/ (_| \__ \__ \| |_| | |_| | (_| | | | (_| |
 |_|   \__,_|___/___/ \____|\__,_|\__,_|_|  \__,_|

          PassGuard v2.0 | By vectoss
    """ + RESET)


def check_password():
    password = getpass.getpass("Enter password: ")

    checks = {
        "Minimum 15 characters": len(password) >= 15,
        "Uppercase letters": bool(re.search(r"[A-Z]", password)),
        "Lowercase letters": bool(re.search(r"[a-z]", password)),
        "Numbers": bool(re.search(r"[0-9]", password)),
        "Special characters": bool(re.search(r"[^\w\s]", password))
    }

    score = sum(checks.values())

    print("\n--- Password Analysis ---")

    for name, passed in checks.items():
        if passed:
            print(f"{GREEN}[+] {name}{RESET}")
        else:
            print(f"{RED}[-] {name}{RESET}")

    if len(password) < 12:
        strength = RED + "WEAK"
    elif len(password) < 15 or score < 4:
        strength = YELLOW + "MEDIUM"
    else:
        strength = GREEN + "STRONG"

    print(f"\nScore: {score}/5")
    print(f"Estimated strength: {strength}{RESET}")
    print("Note: This is a basic heuristic, not a security guarantee.")


def generate_password():
    try:
        length = int(input("Password length (15-128): "))

        if not 15 <= length <= 128:
            print(RED + "Choose a length between 15 and 128." + RESET)
            return

        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        print(f"\n{GREEN}Generated password: {password}{RESET}")

    except ValueError:
        print(RED + "Invalid number." + RESET)


def main():
    banner()

    while True:
        print(CYAN + "\n--- MAIN MENU ---" + RESET)
        print("[1] Check password strength")
        print("[2] Generate secure password")
        print("[3] Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            check_password()
        elif choice == "2":
            generate_password()
        elif choice == "3":
            print(GREEN + "Goodbye!" + RESET)
            break
        else:
            print(RED + "Invalid option." + RESET)


if __name__ == "__main__":
    main()
