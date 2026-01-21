# Write a program which accepets one number and prints count of digit in that numbers.

No = int(input("Enter a number: "))

count = 0
temp = No 

while temp > 0:
    temp = temp // 10
    count += 1

print(count)


