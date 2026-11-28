# Password Strength Checker

A small command-line tool written in Python that checks a password against a set of rules and reports a strength score, a strength level, and which checks passed or failed.

## Features

- Hidden password input (the password is not echoed to the terminal)
- Birth year validation (1995–2026)
- Six scored rules plus one extra check that is not scored
- Score out of 6 and a level: Weak, Medium or Strong
- Clear lists of failed and passed checks

## Rules

| Rule | Scored |
|------|:------:|
| At least 8 characters | Yes |
| At least one digit (0-9) | Yes |
| Both uppercase and lowercase letters | Yes |
| At least one special character (`!@#$%*`) | Yes |
| Not the same as the username (case-insensitive) | Yes |
| Not a common password (e.g. `123456`, `qwerty`, `password`) | Yes |
| Does not contain the birth year | No (extra) |

## Strength levels

| Score | Level |
|:-----:|:------|
| 0–2 | Weak |
| 3–5 | Medium |
| 6 | Strong |

## Requirements

- Python 3.10 or newer (the code uses `match` statements)
- No third-party packages

## Usage

```bash
python password_checker.py
Enter user's birth year: 2006

Password Strength: 4/6
Level: Medium
Failed Checks:
- Must contain both uppercase and lowercase letters.
- Must contain at least one special character (!@#$%*).
Passed Checks:
- At least 8 characters.
- At least one digit (0-9).
- Does not match username.
- Password is not too common.
- Password does not contain birth year. (Extra)
```

## How it works

1. `get_user_info` reads and validates the input.
2. Small single-purpose functions (`has_digit`, `has_uppercase`, `is_not_common_password`, ...) check each rule.
3. `check_password_requirements` collects every result into one dictionary.
4. `calculate_password_strength` and `evaluate_password_strength` turn the results into a score and a level.
5. `build_check_messages` and `print_check_results` build and print the passed and failed messages.