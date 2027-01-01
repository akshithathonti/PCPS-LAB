str1 = input("Enter a sentence: ")

words = str1.split()

reverse = words[::-1]

result = " ".join(reverse)

print("Reversed sentence:", result)