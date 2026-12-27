with open("my_file.txt", "r") as source_file:
    content = source_file.read()

with open("destination.txt", "w") as destination_file:
    destination_file.write(content)

print("File Content Copied Successfully!")
