import os

# The recent-change slot forces real research, so the line reads personal, not blasted.
# A numbered outcome tied to that change gives the stranger a concrete reason to open.
# Four obvious slots keep it refillable for any recipient, company, trigger, or offer.
ENTRY = "Formula: [Name], saw [company] [recent change] — want [specific outcome]?\nExample: Maya, saw Northwind just opened in Austin — want 14 qualified demos there this month?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
