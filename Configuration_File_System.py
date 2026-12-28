import json

# Read Configuration File
with open("config.json", "r") as file:
    config = json.load(file)

# Display Configuration
print("Username:", config["username"])
print("Theme:", config["theme"])
print("Language:", config["language"])
print("Notifications:", config["notifications"])