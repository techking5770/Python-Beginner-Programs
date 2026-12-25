str1 = input("Enter First String: ").lower()
str2 = input("Enter Second String: ").lower()

if sorted(str1) == sorted(str2):
    print("Both Strings are Anagrams")
else:
    print("Both Strings are Not Anagrams")