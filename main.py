"""Forgot-password excuse, one line."""
import os
LINE = "I changed it after the bank scare, taped it under my keyboard, then lent that keyboard to my sister in Depok last Tuesday."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
