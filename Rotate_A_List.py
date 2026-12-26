numbers = [10, 20, 30, 40, 50]

k = int(input("Enter Number of Rotations: "))

k = k % len(numbers)

rotated_list = numbers[-k:] + numbers[:-k] if k != 0 else numbers

print("Original List:", numbers)
print("Rotated List:", rotated_list)