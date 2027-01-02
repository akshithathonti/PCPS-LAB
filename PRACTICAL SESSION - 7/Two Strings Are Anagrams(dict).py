str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

dict1 = {}
dict2 = {}

for ch in str1:
    dict1[ch] = dict1.get(ch, 0) + 1

for ch in str2:
    dict2[ch] = dict2.get(ch, 0) + 1

if dict1 == dict2:
    print("The strings are anagrams")
else:
    print("The strings are not anagrams")