"""Forgot-password excuse, one line."""
import os
LINE = "I changed it after the bank scare and taped the new one under my keyboard, which is now at my sister's house in Depok."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
