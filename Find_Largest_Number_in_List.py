numbers = [10, 25, 5, 80, 45, 60]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest Number:", largest)