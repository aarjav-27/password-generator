import random
import string

char = string.digits + string.ascii_letters + string.punctuation
length = int(input("enter the length of password you need:- "))
password = "" 
for i in range(length):
    password+= random.choice(char)

print(f"Generated password: {password}")