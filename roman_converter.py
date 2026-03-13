ROMAN_DICT = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000
}

NON_REPEATABLE = {"V", "L", "D"}

VALID_SUBTRACTIONS = {
    "I": {"V", "X"},
    "X": {"L", "C"},
    "C": {"D", "M"}
}

INT_TO_ROMAN_MAP = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I")
]


def validate_roman(user_input):
    """Check if the Roman numeral is valid."""
    for letter in user_input:
        if letter not in ROMAN_DICT:
            return False

    count = 1
    for i in range(1, len(user_input)):
        if user_input[i] == user_input[i - 1]:
            count += 1

            if count > 3:
                return False

            if user_input[i] in NON_REPEATABLE:
                return False
        else:
            count = 1

    for i in range(len(user_input) - 1):
        current = user_input[i]
        next_char = user_input[i + 1]

        if ROMAN_DICT[current] < ROMAN_DICT[next_char]:
            if current not in VALID_SUBTRACTIONS:
                return False

            if next_char not in VALID_SUBTRACTIONS[current]:
                return False

    return True


def roman_to_number(user_input):
    """Convert a Roman numeral to an integer."""
    if not validate_roman(user_input):
        return None

    result = 0

    for i in range(len(user_input)):
        next_index = i + 1

        if next_index == len(user_input):
            result += ROMAN_DICT[user_input[i]]
        else:
            if ROMAN_DICT[user_input[i]] < ROMAN_DICT[user_input[next_index]]:
                result -= ROMAN_DICT[user_input[i]]
            else:
                result += ROMAN_DICT[user_input[i]]

    return result


def number_to_roman(num):
    """Convert an integer to a Roman numeral."""
    if num <= 0 or num > 3999:
        return None

    result = ""

    for value, symbol in INT_TO_ROMAN_MAP:
        while num >= value:
            result += symbol
            num -= value

    return result


def show_menu():
    print("1. Convert a Roman numeral to a number")
    print("2. Convert a number to a Roman numeral")
    print("0. Quit the program")


def main():
    while True:
        show_menu()

        while True:
            try:
                choice = int(input("Your choice: "))
                break
            except ValueError:
                print("Invalid choice\n")

        if choice == 1:
            user_input = input("Enter a Roman numeral: ").upper()
            result = roman_to_number(user_input)

            if result is None:
                print("Invalid Roman numeral\n")
            else:
                print(f"{user_input} → {result}\n")

        elif choice == 2:
            while True:
                try:
                    user_input = int(input("Enter a number: "))
                    break
                except ValueError:
                    print("Invalid choice\n")

            result = number_to_roman(user_input)

            if result is None:
                print("Number must be between 1 and 3999\n")
            else:
                print(f"{user_input} → {result}\n")

        elif choice == 0:
            print("Goodbye!")
            break

        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()
