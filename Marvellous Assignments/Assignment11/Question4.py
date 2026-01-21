# Write a program which accepts one number and prints reverse of that number.

No = int(input("Enter a number: "))

reverse = 0
temp = No  # store original number

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

print(reverse)
