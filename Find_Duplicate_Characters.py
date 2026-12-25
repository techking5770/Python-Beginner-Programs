text = input("Enter a String: ")

duplicates = ""

for char in text:
    if text.count(char) > 1 and char not in duplicates:
        duplicates += char

print("Duplicate Characters:", duplicates)