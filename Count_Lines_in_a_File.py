with open("my_file.txt", "r") as file:

    lines = file.readlines()

    total_lines = len(lines)

    print("Total Number of Lines:", total_lines)
