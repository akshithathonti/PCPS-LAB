# Character frequency
string = input("Enter a string: ")
char_freq = {}

for ch in string:
    char_freq[ch] = char_freq.get(ch, 0) + 1

print("Character Frequency:", char_freq)

# Word frequency
sentence = input("Enter a sentence: ")
word_freq = {}

for word in sentence.split():
    word_freq[word] = word_freq.get(word, 0) + 1

print("Word Frequency:", word_freq)