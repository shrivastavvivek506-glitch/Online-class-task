num = int(input("Enter a number: "))
temp = num
total = 0

while num > 0:
    digit = num % 10
    total += digit ** 3
    num //= 10

if total == temp:
    print("Armstrong Number")
else:
    print("Not Armstrong")

print("--------------------------------")


import math

num = int(input("Enter a number: "))
temp = num
total = 0

while num > 0:
    digit = num % 10
    total += math.factorial(digit)
    num //= 10

if total == temp:
    print("Strong Number")
else:
    print("Not Strong Number")