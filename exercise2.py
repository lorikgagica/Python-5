# Exercise 2: Check if a String is a Palindrome

def is_palindrome(text):
    text = "".join(char.lower() for char in text if char.isalnum())
    return text == text[::-1]

input_text = input("Enter a string: ")
if is_palindrome(input_text):
    print(f'"{input_text}" is a palindrome.') # example: Enter a string: A man, A plan, A canal, Panama --> "A man, A plan, A canal, Panama" is a palindrome.
else:
    print(f'"{input_text}" is not a palindrome.')
    
#Additional Practice:
# A. Write a program to count the number of vowels in a string
# B. Create a program to find and replace all email addresses in a text using regex
# C. Write a program to reverse the words in a sentence (not the letters)