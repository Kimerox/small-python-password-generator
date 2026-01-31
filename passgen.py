import random

uppercaseLetters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercaseLetters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
symbols = "!$%&/()}{[]+-#_?=><*~'\\"

up = True
low = True
numbs = True
symbs = True

all = ""

if up:
    all = all + uppercaseLetters

if low:
    all = all + lowercaseLetters

if numbs:
    all = all + numbers

if symbs:
    all = all + symbols

length = 14
amount = 15

for x in range(amount):
    password = "".join(random.sample(all, length))
    print(password)