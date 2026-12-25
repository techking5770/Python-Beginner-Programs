text = input("Enter a String: ")

result = ""

for char in text:
    if char not in result:
        result += char

print("String After Removing Duplicates:", result)