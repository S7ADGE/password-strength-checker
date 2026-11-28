import getpass as gp

SPECIAL_CHARACTERS = "!@#$%*"
COMMON_PASSWORDS = ("123456", "12345678", "qwerty", "12345", "password", "admin", "welcome")


def get_user_info():

    user_name = input("Enter username: ").strip()
    password = gp.getpass("Enter password: ")

    while True:
        
        try:
            birth_year = int(input("Enter user's birth year: "))

            if 1995 <= birth_year <= 2026:
                break

            else:
                print("\t\tOut of range! (1995 to 2026)")
                
        except ValueError:
            print("\t\t--Enter a valid input")

    return user_name, password, birth_year


def has_valid_length(password: str):
    return len(password) >= 8


def has_digit(password: str):
    return any(char.isdigit() for char in password)


def has_uppercase(password: str):
    return any(char.isupper() for char in password)


def has_lowercase(password: str):
    return any(char.islower() for char in password)


def has_special_characters(password: str):
    return any(char in SPECIAL_CHARACTERS for char in password)


def is_not_user_name(user_name: str, password: str):
    return user_name.lower() != password.lower()


def is_not_common_password(password: str):
    return password.lower() not in COMMON_PASSWORDS


def has_no_birth_year(password: str, birth_year: int):
    return str(birth_year) not in password


def check_password_requirements(user_name: str, password: str, birth_year: int):

    valid_length = has_valid_length(password)
    digit = has_digit(password)
    uppercase = has_uppercase(password)
    lowercase = has_lowercase(password)
    special_char = has_special_characters(password)
    user_name_not_match = is_not_user_name(user_name, password)
    not_common_password = is_not_common_password(password)
    no_birth_year = has_no_birth_year(password, birth_year)
    password_requirements = {
                            "valid_length" : valid_length, 
                            "digit" : digit, 
                            "mixedcase" : uppercase and lowercase, 
                            "special_char" : special_char,
                            "user_name_not_match" : user_name_not_match,
                            "not_common_password" : not_common_password,
                            "no_birth_year" : no_birth_year
}

    return password_requirements


def calculate_password_strength(password_requirements: dict[str, bool]):

    score = sum(password_requirements.values())

    if password_requirements["no_birth_year"]:
        score = score - 1
        
    print(f"\nPassword Strength: {score}/6")
    return score


def evaluate_password_strength(score: int):

    match score:

        case 0 | 1 | 2:
            password_level = "Weak"

        case 3 | 4 | 5:
            password_level = "Medium"

        case 6:
            password_level = "Strong"

    print(f"Level: {password_level}")


def build_check_messages(password_requirements: dict[str, bool]):

    failed_checks = []
    passed_checks = []
    
    if password_requirements["valid_length"]:
        passed_checks.append("- At least 8 characters.")

    else:
        failed_checks.append("- Length must be at least 8 characters.")

    if password_requirements["digit"]:
        passed_checks.append("- At least one digit (0-9).")

    else: 
        failed_checks.append("- Must contain at least one digit (0-9).")   
    
    if password_requirements["mixedcase"]:
        passed_checks.append("- Contains both uppercase and lowercase letters.")

    else:
        failed_checks.append("- Must contain both uppercase and lowercase letters.")

    if password_requirements["special_char"]:
        passed_checks.append("- Contains at least one special character (!@#$%*).")
    
    else:
        failed_checks.append("- Must contain at least one special character (!@#$%*).")    
    
    if password_requirements["user_name_not_match"]:
        passed_checks.append("- Does not match username.")

    else:
        failed_checks.append("- Password must not be the same as username.")
        
    if password_requirements["not_common_password"]:
        passed_checks.append("- Password is not too common.")

    else:
        failed_checks.append("- Password is too common.")

    if password_requirements["no_birth_year"]:
        passed_checks.append("- Password does not contain birth year. (Extra)")

    else:
        failed_checks.append("- Password contains birth year. (Extra)")

    return passed_checks, failed_checks


def print_check_results(passed_checks: list[str], failed_checks: list[str]):

    if failed_checks:
        print("Failed Checks:")

        for message in failed_checks:
            print(message)
    
    if passed_checks:
        print("Passed Checks:")   

    for message in passed_checks:
        print(message)
          

def run(user_name: str, password: str, birth_year: int):

    password_requirements = check_password_requirements(user_name, password, birth_year)
    score = calculate_password_strength(password_requirements)
    evaluate_password_strength(score)
    passed_checks, failed_checks = build_check_messages(password_requirements)
    print_check_results(passed_checks, failed_checks)


def main():

    user_name, password, birth_year = get_user_info()
    run(user_name, password, birth_year)
    

main()
