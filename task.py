import random as ra
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
a=[]
for i in range(nr_letters):
    a.append(ra.choice(letters))
for j in range(nr_symbols):
    a.append(ra.choice(symbols))
for k in range(nr_numbers):
    a.append(ra.choice(numbers))
print(a[l] for l in a)
ra.shuffle(a)
print(f"Here's your password: {''.join(a)}")

#
#     print(ra.choice(letters[i]))
#
#
# print("Here is your password: ")

