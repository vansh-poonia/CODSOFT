import random
import string
print ("Password Generator")

length = int(input("Enter password length :"))
all_characters = string.ascii_letters + string.digits
password = ""

for i in range(length) :
    password = password + random.choice(all_characters)

print ("Your password is:",password)