numbers = [10, 25, 5, 80, 45, 60]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Largest Number:", smallest)