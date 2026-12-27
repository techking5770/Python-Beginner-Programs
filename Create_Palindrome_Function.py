
def palindrome_checker(value):
    reverse_value = value[::-1]

    if value == reverse_value:
        return "Palindrome"
    else:
        return "Not a Palindrome"


text = input("Enter a Word or Number: ")

result = palindrome_checker(text)

print(result)
