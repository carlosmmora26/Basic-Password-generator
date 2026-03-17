#!/usr/bin/env python3
import argparse
import string
from secrets import choice

def get_character_set(
    lower: bool = True,
    upper: bool = True,
    digits: bool = True,
    symbols: bool = True,
    exclude_ambiguous: bool = False
) -> str:
    """
    Constructs a string of characters based on the specified categories.

    Args:
        lower: Include lowercase letters.
        upper: Include uppercase letters.
        digits: Include digits.
        symbols: Include punctuation symbols.
        exclude_ambiguous: Exclude similar-looking characters (e.g., l, 1, I, O, 0).

    Returns:
        A string containing all selected characters.

    Raises:
        ValueError: If no character categories are selected.
    """
    characters = ""
    if lower:
        characters += string.ascii_lowercase
    if upper:
        characters += string.ascii_uppercase
    if digits:
        characters += string.digits
    if symbols:
        characters += string.punctuation

    if exclude_ambiguous:
        ambiguous = "il1Lo0O"
        characters = "".join(c for c in characters if c not in ambiguous)

    if not characters:
        raise ValueError("No character categories selected or all characters were excluded.")

    return characters

def generate_password(length: int = 16, charset: str = "") -> str:
    """
    Generates a secure random password of a given length using the provided character set.

    Args:
        length: The desired length of the password.
        charset: The string of characters to choose from.

    Returns:
        A randomly generated password.

    Raises:
        ValueError: If the character set is empty.
    """
    if not charset:
        raise ValueError("Character set cannot be empty.")

    return "".join(choice(charset) for _ in range(length))

def main():
    parser = argparse.ArgumentParser(description="Secure Password Generator")
    parser.add_argument("-l", "--length", type=int, default=16, help="Length of the password (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of passwords to generate (default: 1)")
    parser.add_argument("--lower", dest="lower", action=argparse.BooleanOptionalAction, default=True, help="Include lowercase letters")
    parser.add_argument("--upper", dest="upper", action=argparse.BooleanOptionalAction, default=True, help="Include uppercase letters")
    parser.add_argument("--digits", dest="digits", action=argparse.BooleanOptionalAction, default=True, help="Include digits")
    parser.add_argument("--symbols", dest="symbols", action=argparse.BooleanOptionalAction, default=True, help="Include symbols")
    parser.add_argument("--exclude-ambiguous", dest="exclude_ambiguous", action="store_true", help="Exclude ambiguous characters (il1Lo0O)")

    args = parser.parse_args()

    try:
        charset = get_character_set(
            args.lower,
            args.upper,
            args.digits,
            args.symbols,
            args.exclude_ambiguous
        )
        for _ in range(args.count):
            print(generate_password(args.length, charset))
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
