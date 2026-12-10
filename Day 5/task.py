##PyPassword Generator
import random
import string
 
numbers = (string.digits) #0-9
symbols =list(string.punctuation) #!@#$%^^&*()
letters = list(string.ascii_lowercase) #a-z

print("Welcome to pypassword generator!\nPasswords generated here are highly security conscious")
num_numbers = int(input("How many numbers should your password contain?\n"))
num_letters = int(input("How many letters should your password contain?\n"))
num_symbols = int(input("How many symbols should your password contain?\n"))


#first method to get this done
password = ""
for char in range(0, num_numbers):
    password += random.choice(numbers)

for char in range(0, num_letters):
    password += random.choice(letters)

for char in range(0, num_symbols):
    password += random.choice(symbols)

print(f"Your password is: {password}")



#second method you can get this done; make sure you comment a method out to get that running.
password_list = []
for chr in range(0, num_letters):
    password_list.append(random.choice(letters))

for chr in range(0, num_symbols):
    password_list.append(random.choice(symbols))

for chr in range(0, num_numbers):
    password_list.append(random.choice(numbers))

#print(password_list)
random.shuffle(password_list)
#print(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")
print("Thanks for choosing us!")