from datetime import datetime


def generate_log(entries):
    if not isinstance(entries, list):
        raise ValueError("Input must be a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as f:
        for entry in entries:
            f.write(entry + "\n")

    return filename
