numbers = [1, 2, 3, 4, 5, 7, 8, 9, 10]

n = 10

total = n * (n + 1) // 2

actual_sum = 0

for num in numbers:
    actual_sum += num

missing_number = total - actual_sum

print("Missing Number:", missing_number)