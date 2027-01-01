str1 = input("Enter a string: ")

count = 0

for ch in str1:
    if ch.isalpha() and ch not in "aeiouAEIOU":
        count = count + 1

print("Number of consonants =", count)