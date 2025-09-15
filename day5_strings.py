import re

# Concatenation
""" first = "Hello"
second = "World"
result = first + " " + second # to concatenate both strings/variables
#print(result)

# Slicing
text = "Python Programming"
#print(text[0:6])
#print(text[-11:])

# Formating
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old. ") """

# Common String Methods --> split() ; join() ; replace() ; strip() 
#SPLIT
sentence = "Python is fun"
words = sentence.split()
print(words)

#JOIN
new_sentence = " ".join(words)
print(new_sentence)

#REPLACE
text = "I love Java"
updated_text = text.replace("Java", "Python")
print(updated_text)

#STRIP
messy = "       Hello, World      "
print(messy)
cleaned_text = messy.strip()
print(cleaned_text)
