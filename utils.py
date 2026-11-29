# utils.py  (Member 5)
# Small input helpers used by every module so invalid input never crashes the program.

def get_text(prompt):
    """Keep asking until the user types something non-empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Try again.")


def get_int(prompt, minimum=None):
    """Keep asking until the user types a valid whole number."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Please enter a number >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")