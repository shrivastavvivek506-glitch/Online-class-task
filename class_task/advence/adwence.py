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



print("----------------------------------")

num = int(input("Enter a number: "))
total = 0

for i in range(1, num):
    if num % i == 0:
        total += i

if total == num:
    print("Perfect Number")
else:
    print("Not Perfect Number")