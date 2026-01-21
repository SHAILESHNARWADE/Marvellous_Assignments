# Write a program which accepts one number and prints sum of digits.

No = int(input("Enter a number: "))

sum = 0
temp = No  # store original number

while temp > 0:
    digit = temp % 10
    sum = sum + digit
    temp = temp // 10

print(sum)





