sentence = input("Enter a Sentence: ")

words = sentence.split()

longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print("Longest Word:", longest_word)
print("Length:", len(longest_word))