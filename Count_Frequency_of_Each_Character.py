text = input("Enter a String: ")

for char in text:
    if char not in text[:text.index(char)]:
        print(char, "=", text.count(char))