from pathlib import Path

path = Path(__file__).with_name("bca.txt")

try:
    text = path.read_text(encoding="utf-8")
except FileNotFoundError:
    print("Place bca.txt next to this script.")
else:
    vowel_count = sum(char in "aeiou" for char in text.lower())
    print("File contents:")
    print(text, end="" if text.endswith("\n") else "\n")
    print("Number of vowels:", vowel_count)
