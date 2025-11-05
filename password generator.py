#PASSWORD GENERATOR


import string
from random import *
def generate_password(length,uppercase,lowercase,digits,special):
    character=""
    if uppercase:
        character=character + string.ascii_uppercase
    if lowercase:
        character=character + string.ascii_lowercase
    if digits:
        character= character + string.digits
    if special:
        character=character + string.punctuation
    
    password=""
    for i in range(length):
        password=password +choice(character)
    print("Required password is :", password)

length=int(input("Enter length of password:"))
generate_password(length,uppercase=True,lowercase=False,digits=True,special=False)


