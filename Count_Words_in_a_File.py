with open("my_file.txt", "r") as file:
    content = file.read()

    words = content.split()

    total_words = len(words)

    print("Total Number of Words:", total_words)
