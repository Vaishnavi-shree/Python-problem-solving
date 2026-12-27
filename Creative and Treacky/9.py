# Count Word Frequency in a Sentence
# Take a sentence from the user and count how many times each word appears (case-insensitive).

sentence = input("Enter a sentence: ").lower()
words = sentence.split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)
