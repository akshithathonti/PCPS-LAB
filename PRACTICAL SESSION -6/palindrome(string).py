str1 = input("Enter a string: ")

reverse = str1[::-1]

if str1 == reverse:
    print("The given string is a Palindrome")
else:
    print("The given string is not a Palindrome")