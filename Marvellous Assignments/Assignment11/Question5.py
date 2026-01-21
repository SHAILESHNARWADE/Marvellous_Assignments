# Write a program which accepts one number and checks weather it is palindrome or not.

No = int(input("Enter a number: "))

temp = No
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if reverse == No:
    print(No, "is a palindrome")
else:
    print(No, "is not a palindrome")
