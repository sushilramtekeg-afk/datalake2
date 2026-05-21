import os
import random
import time
from datetime import datetime

# Output directory
OUTPUT_DIR = "generated_txt_files"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Configuration
ROWS_PER_FILE = 20
INTERVAL_SECONDS = 30


def generate_phone_number():
    """
    Generate a 10-character phone number
    containing exactly one special character.
    Example: 98@4561230
    """
    digits = [str(random.randint(0, 9)) for _ in range(9)]

    special_chars = ['@', '#', '$', '%', '&', '*']
    special_char = random.choice(special_chars)

    # Insert special character at random position
    insert_pos = random.randint(0, 9)
    digits.insert(insert_pos, special_char)

    return ''.join(digits)


def generate_txt_file():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data_{timestamp}.txt"
    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w") as file:
        # Header
        file.write("id phone_number\n")

        # Data rows
        for i in range(1, ROWS_PER_FILE + 1):
            phone = generate_phone_number()
            file.write(f"{i} {phone}\n")

    print(f"Generated file: {filepath}")


if __name__ == "__main__":
    print("Generating TXT files every 30 seconds...")

    while True:
        generate_txt_file()
        time.sleep(INTERVAL_SECONDS)