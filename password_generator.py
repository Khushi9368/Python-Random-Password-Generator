# The "''.join()" method is used to concatenate elements of an iterable (like a list tuple) into a single string. The string that '' (join) is called on is used as the separator between the elements.

words = ["Hello", "world", "from", "Python"]
sentence = ' '.join(words) # one tab space in between ''
print(sentence)

characters = ('P', 'y', 't', 'h', 'o', 'n')
word = ''.join(characters)
print(word)


# password generator

import random
import string

charValues = string.ascii_letters + string.punctuation + string.digits
pass_len = 8

# password = ""
# for i in range(pass_len):
#     password += random.choice(charValues)

# List comprehension [function for i in range(n)]

# password = [random.choice(charValues) for i in range(pass_len)]
password = "".join([random.choice(charValues) for i in range(pass_len)]) # "".join is used to add strings
    
print("Your random password is :", password) 