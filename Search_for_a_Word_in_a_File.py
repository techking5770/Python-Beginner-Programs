search_word = input("Enter the word to search: ")

with open("my_file.txt", "r") as file:
    content = file.read()

    words = content.split()

    if search_word.lower() in [word.lower() for word in words]:
        print("Word Found in the File!")
    else:
        print("Word Not Found in the File!")
