import random

letters = ['a','b','c','d','e','f','g','h','i','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols =['!','@','#','$','%','^','&','*','(',')']


print("Welcome to password generator")

nr_numbers = int(input("how many numbers you want in your password"))
nr_letters = int(input("how many letters you want in your password"))
nr_symbols = int(input("how many symbols you want in your password"))

p = []
for number in range(0,nr_letters):
    p.append(letters[random.randint(0,(len(letters)-1))])
for number in range(0,nr_numbers):
    p.append(numbers[random.randint(0,(len(numbers)-1))])
for number in range(0, nr_symbols):
    p.append(symbols[random.randint(0,(len(symbols)-1))])

print(p)

l = ""
for i in range(0, len(p)):
    a = random.randint(0,(len(p)-1))
    l = l + p[a]
    p.pop(a)

print(l)


