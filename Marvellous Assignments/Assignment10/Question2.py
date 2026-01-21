# Write a program which accepts one number and print sum of first N natural numbers.

No = int(input("Emter number:"))

sum = 0 
for i in range(1,No + 1):
  sum = sum + i

print(sum)  