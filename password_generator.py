# password generator

import random
import string

charValues = string.ascii_letters + string.punctuation + string.digits
pass_len = 8

password = "".join([random.choice(charValues) for i in range(pass_len)]) # "".join is used to add strings
    
print("Your random password is :", password) 
